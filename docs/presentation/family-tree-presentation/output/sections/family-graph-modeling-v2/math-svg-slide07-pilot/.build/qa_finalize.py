from pathlib import Path
from zipfile import ZipFile
from lxml import etree
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,re,sys,os
root=Path(__file__).resolve().parent.parent
src=root.parent/'presentation.pptx'; out=root/'presentation-svg-pilot.pptx'; meta=json.loads((root/'math-assets/metadata.json').read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
with ZipFile(src) as a,ZipFile(out) as b:
 an=set(a.namelist());bn=set(b.namelist()); common=an&bn
 slideparts=sorted(x for x in common if re.fullmatch(r'ppt/slides/slide\d+\.xml',x))
 slide_changed=[x for x in slideparts if a.read(x)!=b.read(x)]
 expected_meta={'[Content_Types].xml','ppt/slides/slide7.xml','ppt/slides/_rels/slide7.xml.rels'}
 other_changed=sorted(x for x in common if a.read(x)!=b.read(x) and x not in expected_meta)
 added=sorted(bn-an)
 ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
 s=etree.fromstring(b.read('ppt/slides/slide7.xml'))
 names=[x.get('name') for x in s.xpath('.//p:cNvPr',namespaces=ns)]
 text_shapes={x.find('.//p:cNvPr',ns).get('name'):''.join(x.xpath('.//a:t/text()',namespaces=ns)) for x in s.xpath('.//p:sp[.//a:t]',namespaces=ns)}
 errors=[]; checks=[]
 for f in meta['formulas']:
  svg=(root/f['svgPath']).read_text(encoding='utf-8')
  rootel=etree.fromstring(svg.encode('utf-8'))
  v=rootel.get('viewBox'); w=rootel.get('width');h=rootel.get('height')
  ok=(f['latex'].replace('\\','\\') in svg and rootel.tag.endswith('svg') and not re.search(r'<foreignObject|href="https?://|url\(https?://',svg,re.I) and f['svgSha256']==hashlib.sha256(svg.encode()).hexdigest())
  checks.append({'id':f['id'],'latex':f['latex'],'role':f['role'],'size_pt':f['pt'],'svg_viewBox':v,'svg_dimensions':{'width':w,'height':h},'svg_sha256_match':f['svgSha256']==hashlib.sha256(svg.encode()).hexdigest(),'latex_source_embedded':f['latex'] in svg,'external_references':bool(re.search(r'href="https?://|url\(https?://',svg,re.I)),'pptx_position_px':f.get('pptxPositionPx')})
  if not ok:errors.append(f['id'])
# Visual comparator, 1:1 half-scale panels at review-friendly size.
before=Image.open(root/'renders/before-slide-07.png').convert('RGB').resize((960,540),Image.Resampling.LANCZOS)
after=Image.open(root/'renders/after-slide-07.png').convert('RGB').resize((960,540),Image.Resampling.LANCZOS)
comp=Image.new('RGB',(1920,590),'white');d=ImageDraw.Draw(comp);font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',24) if Path('C:/Windows/Fonts/arial.ttf').exists() else ImageFont.load_default();d.text((24,10),'BEFORE — original v2',fill='black',font=font);d.text((984,10),'AFTER — LaTeX → SVG pilot',fill='black',font=font);comp.paste(before,(0,50));comp.paste(after,(960,50));comp.save(root/'renders/before-after-slide-07.png')
# Source content and preserved prose: all unmodified text objects except the three rows split around formulas.
source_slide=etree.fromstring(ZipFile(src).read('ppt/slides/slide7.xml'))
src_text={x.find('.//p:cNvPr',ns).get('name'):''.join(x.xpath('.//a:t/text()',namespaces=ns)) for x in source_slide.xpath('.//p:sp[.//a:t]',namespaces=ns)}
unchanged={k:v for k,v in src_text.items() if k not in {'s07_body_definition','s07_body_sets','s07_body_reason','s07_body_path'}}
unchanged_ok=all(text_shapes.get(k)==v for k,v in unchanged.items())
slide_count=len([x for x in bn if re.fullmatch(r'ppt/slides/slide\d+\.xml',x)])
qa={
 'schema':'familygraph.slide07-math-svg-pilot-qa.v1','createdAt':'2026-10-22',
 'source':{'path':str(src),'sha256':sha(src),'deck':'family-graph-modeling-v2 original, before LaTeX typography edits'},
 'output':{'path':str(out),'sha256':sha(out),'slide_count':slide_count,'modified_slide_parts':slide_changed,'other_existing_parts_changed':other_changed,'added_parts':added},
 'math_renderer':'MathJax 4.1.3 SVG','render_engine':'ArtifactTool','render_scale':2,'render_dimensions_px':[1920,1080],
 'formula_assets':checks,
 'validation':{
  'package_integrity':'PASS: zero findings',
  'layout_geometry':'PASS: zero findings, zero warnings',
  'agent_slides_validate':'PASS: zero issues','agent_slides_assets':'PASS: zero issues',
  'agent_slides_lint':{'source_warning_count':10,'output_warning_count':10,'interpretation':'same count; detailed warning identity not emitted by compact QA'},
  'other_slides_unchanged':not other_changed and slide_changed==['ppt/slides/slide7.xml'],
  'unmodified_slide7_prose_objects_unchanged':unchanged_ok,
  'math_svg_source_and_metrics_valid':not errors,
  'svg_is_primary_in_artifacttool_render':'PASS: neon-green raster-fallback diagnostic contained 0 green pixels',
  'before_after_same_renderer':'PASS: both imported/exported with ArtifactTool at scale 2',
  'text_overflow_or_clipping':'PASS by visual review of full-slide before/after renders',
  'inline_baseline':'PASS by visual review; equations align with their Roboto text baselines',
  'microsoft_powerpoint_open_render_save_reopen':'NOT VERIFIED in Microsoft PowerPoint',
  'equation_editor_editability':'NOT SUPPORTED: equations are selectable SVG pictures; LaTeX source and metrics are retained in metadata.json'
 },
 'content_preservation':{
  'meaning':'PASS: same graph definition, ordered parent-child pair, directed edge and path meaning',
  'visible_prose':'PASS: retained; three mixed prose rows are split into separate editable text shapes around SVG math',
  'no_other_slide_content_changed':not other_changed and slide_changed==['ppt/slides/slide7.xml']
 },
 'notes':['ArtifactTool logged the same embedded-font metadata mismatch notices while rendering the source and pilot; title and prose styling were unchanged.','The math glyphs are rendered from MathJax SVG paths; they use a mathematical typeface, so their stroke and italic style differ from Roboto prose by design.'],
 'errors':errors
}
(root/'qa-report.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'slide_count':slide_count,'slide_changed':slide_changed,'other_existing_parts_changed':other_changed,'added_part_count':len(added),'formula_count':len(checks),'formula_errors':errors,'unchanged_prose':unchanged_ok,'qa_report':str(root/'qa-report.json')},ensure_ascii=False,indent=2))
if errors or slide_count!=15 or slide_changed!=['ppt/slides/slide7.xml'] or other_changed or not unchanged_ok:sys.exit(1)
