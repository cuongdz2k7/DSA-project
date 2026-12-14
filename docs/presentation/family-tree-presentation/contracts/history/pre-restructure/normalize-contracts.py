from pathlib import Path
import json,shutil,zipfile
from lxml import etree as E
o=Path(__file__).resolve().parent
raw=o/'extraction-raw'; raw.mkdir(exist_ok=True)
names=['template_catalog.json','content_layout_catalog.json','archetypes.json','resolved_manifest.json','slides_manifest.json','slide_analysis.json']
for name in names:
    if not (raw/name).exists():shutil.copy2(o/name,raw/name)
def load(n):return json.loads((o/n).read_text(encoding='utf8'))
def save(n,d): (o/n).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
with zipfile.ZipFile(o.parents[1]/'docs/presentation/templates/Invoice Theme for SME by Slidesgo.pptx') as z:
    root=E.fromstring(z.read('ppt/theme/theme3.xml')); ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
    palette={E.QName(e).localname:e[0].get('val') for e in root.xpath('//a:clrScheme/*',namespaces=ns)}
palette.update(bg1=palette['lt1'],bg2=palette['lt2'],tx1=palette['dk1'],tx2=palette['dk2'])
t=load('template_catalog.json');t['theme_colors']=palette;save('template_catalog.json',t)
r=load('resolved_manifest.json');r['theme']['palette']=palette
r['theme']['semantic_colors'].update(text_dark=palette['dk1'],text_light=palette['lt1'],primary=palette['accent1'],background=palette['lt1'])
save('resolved_manifest.json',r)
m=load('slides_manifest.json')
for s in m['slides']: s['screenshot_path']=f"slide_screenshots/slide_{s['slide_number']:03d}.png"
save('slides_manifest.json',m)
shutil.copy2(o/'template_catalog.json',o/'template_layout.json')
shutil.copy2(o/'content_layout_catalog.json',o/'content_layout.json')
profile={'name':'family-tree','template_path':'base_template.pptx','content_layout_catalog_path':'content_layout.json','archetypes_catalog_path':'archetypes.json','primary_color_hex':palette['accent1'],'text_color_light':palette['lt1'],'text_color_dark':palette['dk1'],'default_font_size_pt':12,'allowed_fonts':['Prata','Roboto'],'allowed_colors_hex':['000000','FFFFFF','A1A8C0','E1E5EE'],'min_font_size_pt':10,'max_font_size_pt':80,'default_layout_index':4,'icon_pack_dir':'icons'}
if not list((o/'icons').glob('*.xml')):profile.pop('icon_pack_dir')
save('design-profile.json',profile)
save('contract-corrections.json',{'raw_directory':'extraction-raw','corrections':[{'files':['template_catalog.json','resolved_manifest.json'],'reason':'Extractor chose theme1.xml from resource master. Content master1 relates to theme3.xml. Replaced theme palette only with measured primary-master palette.'},{'files':['slides_manifest.json'],'reason':'Added paths for 52 separately rendered source screenshots.'},{'files':['template_layout.json','content_layout.json'],'reason':'Byte copies under skill-documented names; current CLI uses template_catalog.json/content_layout_catalog.json.'}],'deliberately_not_changed':['Native layouts, masters and original PPTX','Automatic compatibility scores and inferred content boxes; limitations documented in catalog.'],'profile_primary_caution':'accent1 is white. Explicitly set dark text / dk2 for new content. Do not use primary_color_hex for text on white.'})
print('profile',profile)
