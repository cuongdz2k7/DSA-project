"""Read-only checks of migrated artifacts; writes only relocation-validation.json."""
from pathlib import Path
import ast,hashlib,json,re,zipfile,posixpath
from lxml import etree as E
from pptx import Presentation
from PIL import Image

o=Path(__file__).resolve().parent
project=o.parent
repo=project.parents[2]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
errors=[]
manifest=load(o/'migration-manifest.json')
preserved=0
for entry in manifest['files']:
    current=repo/entry['new_path']
    backup=o/'history/pre-restructure'/entry['relative']
    if current.is_file() and sha(current)==entry['sha256']:preserved+=1
    elif backup.is_file() and sha(backup)==entry['sha256']:preserved+=1
    else:errors.append('Original bytes missing: '+entry['old_path'])

json_checked=0
for folder in [o,o/'history/pre-restructure',o/'extraction-raw',o/'extraction-upstream']:
    for f in folder.glob('*.json'):
        try:load(f);json_checked+=1
        except Exception as ex:errors.append(f'{f}: {ex}')

profile=load(o/'design-profile.json')
for key in ['template_path','content_layout_catalog_path','archetypes_catalog_path','icon_pack_dir']:
    if not (o/profile[key]).exists():errors.append('Missing profile target: '+key)
profile_schema=load(o/'design-profile-schema.json')['schema']
unknown=set(profile)-set(profile_schema['properties'])
if unknown:errors.append('Unknown profile fields: '+str(unknown))

snap=o/'history/pre-restructure'
path_keys={'source_template','source_path','template_path','source','path','screenshot_path','project_dir'}
def without_paths(value):
    if isinstance(value,list):return [without_paths(v) for v in value]
    if isinstance(value,dict):return {k:without_paths(v) for k,v in value.items() if k not in path_keys}
    return value
semantic=[]
for name in ['resolved_manifest.json','template_catalog.json','template_layout.json','content_layout_catalog.json','content_layout.json','archetypes.json','slides_manifest.json','slide_analysis.json','design-profile.json','pptx-evidence.json']:
    same=without_paths(load(o/name))==without_paths(load(snap/name))
    semantic.append({'file':name,'non_path_data_unchanged':same})
    if not same:errors.append('Analysis data changed: '+name)

src=project/'templates/template.pptx'
if sha(src)!=manifest['template']['sha256']:errors.append('Template hash changed')
p=Presentation(src);base=Presentation(o/'base_template.pptx')
package={'source_slides':len(p.slides),'base_slides':len(base.slides),'base_masters':len(base.slide_masters),'base_layouts':sum(len(m.slide_layouts) for m in base.slide_masters)}
with zipfile.ZipFile(src) as z,zipfile.ZipFile(o/'base_template.pptx') as b:
    package.update(source_crc_error=z.testzip(),base_crc_error=b.testzip())
    canonical=lambda e:(e.tag,tuple(sorted(e.attrib.items())),e.text or '',tuple(canonical(c) for c in e))
    parts=[n for n in z.namelist() if n.endswith('.xml') and n.startswith(('ppt/slideMasters/','ppt/slideLayouts/','ppt/theme/')) and '/_rels/' not in n]
    package['design_xml_parts_semantically_preserved']=all(n in b.namelist() and canonical(E.fromstring(z.read(n)))==canonical(E.fromstring(b.read(n))) for n in parts)
    missing=[]
    for n in b.namelist():
        if not n.endswith('.rels'):continue
        folder=posixpath.dirname(posixpath.dirname(n))
        for r in E.fromstring(b.read(n)):
            if r.get('TargetMode')=='External':continue
            t=r.get('Target').split('#')[0]
            dest=t.lstrip('/') if t.startswith('/') else posixpath.normpath(posixpath.join(folder,t))
            if dest not in b.namelist():missing.append(dest)
    package['missing_relationship_targets']=missing
if package['base_slides']!=0 or package['missing_relationship_targets'] or not package['design_xml_parts_semantically_preserved']:errors.append('Base package validation failed')

images=list((o/'slide_screenshots').glob('slide_*.png'))
for f in images:
    with Image.open(f) as im:im.verify()
if len(images)!=52:errors.append('Expected 52 source screenshots')
icons=len(list((o/'icons').glob('*.xml')))
if icons!=675:errors.append('Icon pack count changed')
screens=load(o/'slides_manifest.json')['slides']
for s in screens:
    if not (o/s['screenshot_path']).is_file():errors.append('Broken screenshot link')

active_jsons=['resolved_manifest.json','template_catalog.json','template_layout.json','archetypes.json','slides_manifest.json','slide_analysis.json','pptx-evidence.json']
for name in active_jsons:
    d=load(o/name)
    for key in ['template_path','source_template','source_path','source']:
        if key in d and isinstance(d[key],str) and not (o/d[key]).exists():errors.append(f'Broken source path {name}:{key}')
links_checked=0
for folder in [project,o,project/'rules',project/'content',project/'deck',project/'output']:
    for f in folder.glob('*.md'):
        for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',f.read_text(encoding='utf8')):
            if re.match(r'^\w+://',target) or target.startswith('#'):continue
            target=target.split('#')[0]
            if not (f.parent/target).exists():errors.append(f'Broken Markdown link: {f.name} -> {target}')
            links_checked+=1
for f in o.glob('*.py'):ast.parse(f.read_text(encoding='utf8'),filename=str(f))
preflight=load(o/'preflight.json')
if preflight.get('ok') is not True:errors.append('Preflight failed')
future_outputs=[project/'deck/slides.json',project/'output/presentation.pptx',project/'output/qa-report.json']
if any(f.exists() for f in future_outputs):errors.append('Unexpected later-phase artifact')
result={'ok':not errors,'date':'2026-10-22','project_root':str(project),'preserved_original_files':preserved,'original_file_count':manifest['source_file_count'],'template_sha256':sha(src),'json_files_parsed':json_checked,'analysis_semantic_comparison':semantic,'package':package,'source_screenshots':len(images),'icons_xml':icons,'markdown_links_checked':links_checked,'preflight_ok':preflight.get('ok'),'preflight_warning_count':preflight.get('summary',{}).get('by_severity',{}).get('warning',0),'phase2_ruleset_created':False,'slides_created':False,'historical_paths':'Retained only as provenance in immutable snapshots, raw extraction and migration logs; runtime cache is preserved opaque.','errors':errors}
(o/'relocation-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(result,ensure_ascii=False,indent=2))
raise SystemExit(0 if result['ok'] else 1)
