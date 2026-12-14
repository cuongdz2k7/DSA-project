from pathlib import Path
import json,zipfile,hashlib,collections,posixpath
from lxml import etree as E
from pptx import Presentation
from PIL import Image
o=Path(__file__).resolve().parent
src=o.parents[1]/'docs/presentation/templates/Invoice Theme for SME by Slidesgo.pptx'
def save(n,d): (o/n).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def load(n): return json.loads((o/n).read_text(encoding='utf8'))
ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main'}
p=Presentation(src); base=Presentation(o/'base_template.pptx')
inventory=[]; raster=[]; themes=[]; evidence=load('pptx-evidence.json')
with zipfile.ZipFile(src) as z,zipfile.ZipFile(o/'base_template.pptx') as bz:
    for mi,m in enumerate(p.slide_masters):
        reltheme=[str(rel.target_part.partname) for rel in m.part.rels.values() if rel.reltype.endswith('/theme')]
        rows=[]
        for li,l in enumerate(m.slide_layouts):
            pics=[]
            for s in l.shapes:
                if E.QName(s._element).localname=='pic':
                    pics.append({'shape_id':s.shape_id,'name':s.name,'bbox_in':[round(getattr(s,k)/914400,4) for k in ['left','top','width','height']]})
            rows.append({'local_index':li,'part':str(l.part.partname),'name':l.name,'picture_shapes':pics,'used_slides':[i+1 for i,s in enumerate(p.slides) if s.slide_layout.part.partname==l.part.partname]})
        inventory.append({'master_index':mi,'part':str(m.part.partname),'name':m.name,'theme_parts':reltheme,'layout_count':len(m.slide_layouts),'layouts':rows})
    for name in z.namelist():
        if name.startswith(('ppt/slides/slide','ppt/slideLayouts/slideLayout','ppt/slideMasters/slideMaster')) and name.endswith('.xml'):
            root=E.fromstring(z.read(name));pics=root.xpath('//p:pic',namespaces=ns)
            if pics:raster.append({'part':name,'count':len(pics),'shape_ids':[a.get('id') for a in root.xpath('//p:pic/p:nvPicPr/p:cNvPr',namespaces=ns)]})
    internal_missing=[]
    for name in bz.namelist():
        if not name.endswith('.rels'):continue
        folder=posixpath.dirname(posixpath.dirname(name))
        for rel in E.fromstring(bz.read(name)):
            if rel.get('TargetMode')=='External':continue
            target=rel.get('Target'); target=target.split('#')[0]
            dest=target.lstrip('/') if target.startswith('/') else posixpath.normpath(posixpath.join(folder,target))
            if dest not in bz.namelist(): internal_missing.append({'rel_part':name,'target':dest})
    canonical=lambda e:(e.tag,tuple(sorted(e.attrib.items())),e.text or '',tuple(canonical(c) for c in e))
    semantic={}
    for prefix in ['ppt/slideMasters/','ppt/slideLayouts/','ppt/theme/']:
        names=[n for n in z.namelist() if n.startswith(prefix) and n.endswith('.xml') and '/_rels/' not in n]
        semantic[prefix]={'count':len(names),'equal':all(n in bz.namelist() and canonical(E.fromstring(z.read(n)))==canonical(E.fromstring(bz.read(n))) for n in names)}
    package={'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'base_sha256':hashlib.sha256((o/'base_template.pptx').read_bytes()).hexdigest(),'source_zip_crc_error':z.testzip(),'base_zip_crc_error':bz.testzip(),'base_slides':len(base.slides),'source_slides':len(p.slides),'base_masters':len(base.slide_masters),'base_layouts_all_masters':sum(len(m.slide_layouts) for m in base.slide_masters),'source_layouts_all_masters':sum(len(m.slide_layouts) for m in p.slide_masters),'missing_internal_relationship_targets':internal_missing,'semantic_xml_preservation':semantic,'powerpoint_application_open_test':'not_performed; Microsoft PowerPoint unavailable'}
save('all-masters-inventory.json',inventory);save('raster-inventory.json',raster);save('package-validation.json',package)
r=load('resolved_manifest.json'); unique={a['layout_index']:a for ar in r['archetypes'].values() for a in ar.get('resolved_layouts',[])}
resolved={aid:len(a['resolved_layouts']) for aid,a in r['archetypes'].items() if a.get('resolved_layouts')}
save('comprehension-gate.json',{'status':'answered; primary-theme correction applied','palette':r['theme']['palette'],'resolved_archetypes':resolved,'resolved_archetype_count':len(resolved),'split_panels_detected':[a['layout_name'] for a in unique.values() if a.get('capabilities',{}).get('is_split_panel')],'split_panel_limitation':'No split panel is flagged by extractor. Visual side-zone layouts include TITLE (0), CUSTOM (16), SECTION_HEADER_1 (25). These are manual visual classifications, not extractor flags.','color_zones_by_layout':{str(k):v.get('color_zones',[]) for k,v in unique.items()},'color_zone_limitation':'No explicit color_zones/text_color entries. Do not invent them. Use measured dark ink on white and preserve white text on navy resources.'})
jsons=[f for f in o.glob('*.json') if f.stat().st_size>0];errors=[]
for f in jsons:
    try:json.loads(f.read_text(encoding='utf-8-sig'))
    except Exception as ex:errors.append({'file':f.name,'error':str(ex)})
screens=list((o/'slide_screenshots').glob('slide_*.png'))
for f in screens:
    with Image.open(f) as im: im.verify()
preflight=load('preflight.json')
save('phase1-validation.json',{'root_json_files_checked':len(jsons),'json_errors':errors,'screenshots':len(screens),'screenshots_opened_by_pillow':True,'resolved_archetypes':len(resolved),'icons_xml':len(list((o/'icons').glob('*.xml'))),'preflight_ok':preflight.get('ok'),'preflight_issues':preflight.get('issues'),'source_sha256_unchanged':package['source_sha256']=='f30578a482eeb84d5de890fe3b64466786c282d81a9bb38c8fa30d7d640e8ad9','package':package})
print(json.dumps({'json_errors':errors,'screenshots':len(screens),'package':package},indent=2))
