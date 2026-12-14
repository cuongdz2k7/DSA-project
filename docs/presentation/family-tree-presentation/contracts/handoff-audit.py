"""Audit existing Phase 1 artifacts without regenerating or normalizing them."""
from pathlib import Path
import ast,hashlib,json,collections,re,zipfile,posixpath,datetime
from lxml import etree as E
from PIL import Image
from pptx import Presentation

o=Path(__file__).resolve().parent
project=o.parent
repo=project.parents[2]
ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main'}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
save=lambda name,data:(o/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
generated={'handoff-audit.py','handoff-audit.json','handoff-inventory.json','handoff-preflight.json','phase2-handoff.md'}
runtime={'.tools','.uv-cache','.uv-tools'}
errors=[];counts=collections.Counter();rows=[];parsed=collections.Counter()
for f in sorted(o.rglob('*')):
    if not f.is_file() or f.parent==o and f.name in generated:continue
    rel=f.relative_to(o);first=rel.parts[0]
    group='runtime' if first in runtime else ('history' if first=='history' else ('raw_extraction' if first.startswith('extraction-') else ('icons' if first=='icons' else ('screenshots' if first=='slide_screenshots' else 'active'))))
    counts[group]+=1
    row={'path':rel.as_posix(),'group':group,'bytes':f.stat().st_size,'sha256':sha(f)}
    if group!='runtime':
        try:
            if f.suffix=='.json':load(f);parsed['json']+=1
            elif f.suffix=='.xml':E.parse(str(f));parsed['xml']+=1
            elif f.suffix=='.png':
                with Image.open(f) as im:row['size_px']=list(im.size);im.verify()
                parsed['png']+=1
            elif f.suffix in {'.md','.txt','.log','.py','.mjs','.ps1'}:
                f.read_text(encoding='utf-8-sig');parsed['utf8_text']+=1
                if f.suffix=='.py':ast.parse(f.read_text(encoding='utf8'),filename=str(f));parsed['python_ast']+=1
            elif f.suffix=='.pptx':
                with zipfile.ZipFile(f) as z:
                    if z.testzip():raise ValueError('ZIP CRC error')
                parsed['pptx_crc']+=1
        except Exception as ex:errors.append({'file':rel.as_posix(),'error':str(ex)})
    rows.append(row)
save('handoff-inventory.json',{'date':'2026-10-22','scope':'Every pre-existing file under contracts; runtime bytes inventoried, not treated as slide contracts or executed exhaustively. New handoff files excluded.','groups':dict(counts),'files':rows})

source=project/'templates/template.pptx';base=o/'base_template.pptx'
p=Presentation(source);b=Presentation(base)
def walk(shapes):
    for s in shapes:
        yield s
        if s.shape_type==6:yield from walk(s.shapes)
source_slides=[]
for i,s in enumerate(p.slides,1):
    shapes=list(walk(s.shapes))
    source_slides.append({'slide':i,'layout_part':str(s.slide_layout.part.partname),'layout_name':s.slide_layout.name,'master_part':str(s.slide_layout.slide_master.part.partname),'text_shapes':sum(a.has_text_frame for a in shapes),'tables':sum(a.has_table for a in shapes),'charts':sum(a.has_chart for a in shapes),'picture_elements':sum(E.QName(a._element).localname=='pic' for a in shapes),'native_connectors':len(s._element.xpath('.//p:cxnSp'))})
masters=[]
for mi,m in enumerate(p.slide_masters):
    layouts=[]
    for li,l in enumerate(m.slide_layouts):
        ph=[]
        for a in l.placeholders:
            body=a._element.find('.//{'+ns['a']+'}bodyPr')
            level=a._element.findall('.//{'+ns['a']+'}lstStyle/{'+ns['a']+'}lvl1pPr/{'+ns['a']+'}defRPr')
            ph.append({'idx':a.placeholder_format.idx,'type':str(a.placeholder_format.type),'geometry_in':[round(getattr(a,k)/914400,4) for k in ['left','top','width','height']],'level1_defRPr':[E.tostring(e).decode() for e in level],'body_insets_emu':{k:v for k,v in body.attrib.items() if k.endswith('Ins')} if body is not None else {}})
        layouts.append({'index':li,'name':l.name,'part':str(l.part.partname),'sample_slides':[x['slide'] for x in source_slides if x['layout_part']==str(l.part.partname)],'placeholders':ph,'inherited_pictures':len(l._element.xpath('.//p:pic')),'non_placeholder_shapes':sum(not s.is_placeholder for s in l.shapes)})
    masters.append({'index':mi,'part':str(m.part.partname),'name':m.name,'themes':[str(r.target_part.partname) for r in m.part.rels.values() if r.reltype.endswith('/theme')],'layout_count':len(layouts),'layouts':layouts})
with zipfile.ZipFile(source) as z,zipfile.ZipFile(base) as bz:
    canon=lambda e:(e.tag,tuple(sorted(e.attrib.items())),e.text or '',tuple(canon(c) for c in e))
    design=[n for n in z.namelist() if n.endswith('.xml') and n.startswith(('ppt/slideMasters/','ppt/slideLayouts/','ppt/theme/')) and '/_rels/' not in n]
    preserved=all(n in bz.namelist() and canon(E.fromstring(z.read(n)))==canon(E.fromstring(bz.read(n))) for n in design)
    themes={}
    for n in design:
        if n.startswith('ppt/theme/'):
            root=E.fromstring(z.read(n));themes[n]={'palette':{E.QName(e).localname:e[0].get('val') for e in root.xpath('//a:clrScheme/*',namespaces=ns)},'fonts':[(E.QName(e.getparent()).localname,e.get('typeface')) for e in root.xpath('//a:fontScheme/*/a:latin',namespaces=ns)]}
    missing=[]
    for n in bz.namelist():
        if not n.endswith('.rels'):continue
        folder=posixpath.dirname(posixpath.dirname(n))
        for r in E.fromstring(bz.read(n)):
            if r.get('TargetMode')=='External':continue
            t=r.get('Target').split('#')[0];target=t.lstrip('/') if t.startswith('/') else posixpath.normpath(posixpath.join(folder,t))
            if target not in bz.namelist():missing.append(target)
    master1=E.fromstring(z.read('ppt/slideMasters/slideMaster1.xml'))
    styles=[]
    for s in master1.xpath('//p:sp[p:nvSpPr/p:nvPr/p:ph]',namespaces=ns):
        styles.append({'placeholder':dict(s.xpath('p:nvSpPr/p:nvPr/p:ph',namespaces=ns)[0].attrib),'level1':[(E.QName(e).localname,dict(e.attrib)) for e in s.xpath('p:txBody/a:lstStyle/a:lvl1pPr/a:defRPr | p:txBody/a:lstStyle/a:lvl1pPr/a:defRPr/*',namespaces=ns)]})
    transitions=[n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml',n) and E.fromstring(z.read(n)).xpath('//p:transition|//p:timing',namespaces=ns)]

r=load(o/'resolved_manifest.json');profile=load(o/'design-profile.json');schema=load(o/'design-profile-schema.json')['schema']
aliases={'template_alias_equal':sha(o/'template_catalog.json')==sha(o/'template_layout.json'),'content_alias_equal':sha(o/'content_layout_catalog.json')==sha(o/'content_layout.json')}
source_paths=[]
for n in ['resolved_manifest.json','template_catalog.json','template_layout.json','archetypes.json','slides_manifest.json','slide_analysis.json','pptx-evidence.json']:
    d=load(o/n)
    for key in ['source','source_template','source_path','template_path']:
        if key in d and isinstance(d[key],str):source_paths.append({'file':n,'key':key,'value':d[key],'exists':(o/d[key]).exists()})
unknown=list(set(profile)-set(schema['properties']))
links=[]
for key in ['template_path','content_layout_catalog_path','archetypes_catalog_path','icon_pack_dir']:
    links.append({'key':key,'path':profile[key],'exists':(o/profile[key]).exists()})
resolved={k:len(v['resolved_layouts']) for k,v in r['archetypes'].items() if v.get('resolved_layouts')}
unique={l['layout_index']:l for v in r['archetypes'].values() for l in v.get('resolved_layouts',[])}
binding333=sum(json.dumps(l).count('333333') for v in r['archetypes'].values() for l in v.get('resolved_layouts',[]))
manifest=load(o/'slides_manifest.json')
screens_ok=all((o/s['screenshot_path']).is_file() for s in manifest['slides'])
migration=load(o/'migration-manifest.json');legacy=[]
for e in migration['files']:
    current=repo/e['new_path'];backup=o/'history/pre-restructure'/e['relative']
    if not (current.is_file() and sha(current)==e['sha256'] or backup.is_file() and sha(backup)==e['sha256']):legacy.append(e['old_path'])
external={str(f.relative_to(project)):sha(f) for folder in ['rules','content','deck','output'] for f in (project/folder).rglob('*') if f.is_file()}
preflight=load(o/'handoff-preflight.json') if (o/'handoff-preflight.json').exists() else {'ok':False,'issues':[{'message':'Fresh handoff preflight file missing'}]}
package={'template_sha256':sha(source),'template_hash_matches_phase1':sha(source)=='f30578a482eeb84d5de890fe3b64466786c282d81a9bb38c8fa30d7d640e8ad9','base_sha256':sha(base),'source_slides':len(p.slides),'base_slides':len(b.slides),'masters':len(b.slide_masters),'layouts_all_masters':sum(len(m.slide_layouts) for m in b.slide_masters),'theme_count':len(themes),'design_xml_semantically_preserved':preserved,'missing_relationship_targets':missing,'slide_dimensions_in':[p.slide_width/914400,p.slide_height/914400]}
for condition,msg in [(not all(aliases.values()),'Alias mismatch'),(bool(unknown),'Unknown design-profile field'),(not screens_ok,'Screenshot reference missing'),(not preserved,'Base changed design XML'),(bool(missing),'Base has missing relationship'),(bool(legacy),'Migration originals missing'),(not all(a['exists'] for a in links+source_paths),'Active path missing')]:
    if condition:errors.append({'error':msg})
if preflight.get('ok') is not True:errors.append({'error':'Fresh preflight failed'})
result={'date':'2026-10-22','ok':not errors,'scope':'Phase 1 handoff only; no source contracts, rules, content or deck modified. Runtime inventoried but not source-reviewed as design material.','inventory_groups':dict(counts),'files_inventoried':len(rows),'parsed':dict(parsed),'errors':errors,'package':package,'masters':masters,'themes':themes,'master1_placeholder_styles':styles,'source_slides':source_slides,'source_slides_with_timing_or_transition':transitions,'aliases':aliases,'profile_unknown_fields':unknown,'profile_paths':links,'source_paths':source_paths,'resolved_archetypes':resolved,'split_panel_flags':[l['layout_name'] for l in unique.values() if l.get('capabilities',{}).get('is_split_panel')],'color_zones_present':any(l.get('color_zones') for l in unique.values()),'fallback_333333_occurrences_in_bindings':binding333,'screenshot_references_ok':screens_ok,'migration_originals_missing':legacy,'preserved_original_file_count':migration['source_file_count']-len(legacy),'protected_files_sha256':external,'existing_profile':profile}
save('handoff-audit.json',result)
result['fresh_preflight']={'file':'handoff-preflight.json','ok':preflight.get('ok'),'summary':preflight.get('summary'),'issues':preflight.get('issues')}
save('handoff-audit.json',result)
print(json.dumps({k:v for k,v in result.items() if k in ['ok','inventory_groups','files_inventoried','parsed','errors','package','resolved_archetypes','fallback_333333_occurrences_in_bindings','preserved_original_file_count','source_slides_with_timing_or_transition']},ensure_ascii=False,indent=2))
