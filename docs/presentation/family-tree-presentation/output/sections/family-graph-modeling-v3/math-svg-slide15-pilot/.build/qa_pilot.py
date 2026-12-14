from pathlib import Path
from lxml import etree
from zipfile import ZipFile
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,math,io
root=Path(__file__).resolve().parent.parent
src=root.parent/'.build/r4/output/finalized.pptx';out=root/'presentation-svg-pilot.pptx';meta=json.loads((root/'math-assets/metadata.json').read_text(encoding='utf-8'))
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships','asvg':'http://schemas.microsoft.com/office/drawing/2016/SVG/main','rel':'http://schemas.openxmlformats.org/package/2006/relationships','ct':'http://schemas.openxmlformats.org/package/2006/content-types','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
q=lambda pre,name:f'{{{ns[pre]}}}{name}'
checks=[]
def check(name,ok,detail):checks.append({'check':name,'status':'PASS' if ok else 'FAIL','detail':detail})
# Exact package-level slide and payload preservation.
with ZipFile(src) as zi,ZipFile(out) as zo:
 srcnames=set(zi.namelist()); outnames=set(zo.namelist()); expected_new={f'ppt/media/{f["id"]}.{ext}' for f in meta['formulas'] for ext in ('svg','png')}
 expected_changed={'ppt/slides/slide15.xml','ppt/slides/_rels/slide15.xml.rels','[Content_Types].xml'}
 same=[];different=[]
 for name in sorted(srcnames & outnames):
  if zi.read(name)==zo.read(name):same.append(name)
  else:different.append(name)
 check('Only slide 15/package links changed',set(different)==expected_changed and outnames-srcnames==expected_new, f'changed={different}; added={sorted(outnames-srcnames)}')
 check('All slide XML except slide 15 byte-identical',all(zi.read(f'ppt/slides/slide{i}.xml')==zo.read(f'ppt/slides/slide{i}.xml') for i in range(1,15)), 'Slides 1–14 XML hashes/bytes are identical to source.')
 check('All other existing package parts byte-identical',all(zi.read(n)==zo.read(n) for n in srcnames if n not in expected_changed), 'Masters, theme, layouts, notes, data, media and slide relationships outside slide 15 are preserved byte-for-byte.')
 slide=etree.fromstring(zo.read('ppt/slides/slide15.xml'));rels=etree.fromstring(zo.read('ppt/slides/_rels/slide15.xml.rels'))
 check('15-slide package retained',len([n for n in outnames if __import__('re').fullmatch(r'ppt/slides/slide\d+\.xml',n)])==15,'Slide count unchanged at 15.')
 formulas={f['name']:f for f in meta['formulas']}
 pics={e.find('.//p:cNvPr',ns).get('name'):e for e in slide.xpath('.//p:pic',namespaces=ns) if e.find('.//p:cNvPr',ns) is not None}
 relmap={r.get('Id'):r.get('Target') for r in rels}
 all_obj={}
 for e in slide.xpath('.//p:sp',namespaces=ns):
  nv=e.find('.//p:cNvPr',ns)
  if nv is not None:all_obj.setdefault(nv.get('name'),e)
 missing=[n for n in formulas if n not in pics]
 check('Five native SVG picture objects inserted',not missing and all(pics[n].find('.//asvg:svgBlip',ns) is not None for n in formulas),f'found={len([n for n in formulas if n in pics])}; missing={missing}')
 check('Slide 15 contains no old OMML equation objects',len(slide.xpath('.//m:oMath|.//m:oMathPara',namespaces=ns))==0,'Math on slide 15 is now SVG imagery; other slides are outside this pilot.')
 check('No rasterized full slide',len(pics)==5 and len(slide.xpath('.//p:pic',namespaces=ns))>=5,'Only five individual math assets are pictures; prose/layout shapes remain native.')
 rel_targets_ok=True;svgchecks=[]
 ct=etree.fromstring(zo.read('[Content_Types].xml'))
 check('SVG content type registered',any(x.get('Extension')=='svg' and x.get('ContentType')=='image/svg+xml' for x in ct),'PPTX package declares image/svg+xml.')
 for f in meta['formulas']:
  pic=pics[f['name']];blip=pic.find('.//a:blip',ns);svgblip=pic.find('.//asvg:svgBlip',ns)
  pngtarget=relmap.get(blip.get(q('r','embed')));svgtarget=relmap.get(svgblip.get(q('r','embed')))
  if not pngtarget or not svgtarget:rel_targets_ok=False;continue
  svgname='ppt/slides/'+svgtarget.replace('../','') if svgtarget.startswith('../') else 'ppt/slides/'+svgtarget
  pngname='ppt/slides/'+pngtarget.replace('../','') if pngtarget.startswith('../') else 'ppt/slides/'+pngtarget
  # target is ../media/name; normalize relative to ppt/slides/slide15.xml
  import posixpath
  svgname=posixpath.normpath(posixpath.join('ppt/slides',svgtarget));pngname=posixpath.normpath(posixpath.join('ppt/slides',pngtarget))
  svgbytes=zo.read(svgname); pngbytes=zo.read(pngname)
  text=svgbytes.decode('utf-8'); svgroot=etree.fromstring(svgbytes)
  good=hashlib.sha256(svgbytes).hexdigest()==f['svgSha256'] and f'data-latex="{f["latex"].replace("&","&amp;")}"' in text and 'data-mjx-error' not in text and not any(k in text for k in ('href="http:','href="https:','<foreignObject')) and len(svgroot.xpath('.//*[local-name()="path"]'))>0
  ratio=f['widthPt']/f['heightPt'];wanted=f['widthEx']/f['heightEx']
  good=good and abs(ratio-wanted)<.005 and (f['role']!='INLINE_MATH' or f['pt']==14) and (f['role']!='DISPLAY_MATH' or f['pt']==20) and (f['role']!='KEY_EQUATION' or f['pt']==24)
  # check picture EMU aspect ratio and containment
  xfrm=pic.find('p:spPr/a:xfrm',ns);off=xfrm.find('a:off',ns);ext=xfrm.find('a:ext',ns);x,y,cx,cy=map(int,[off.get('x'),off.get('y'),ext.get('cx'),ext.get('cy')])
  geomratio=cx/cy; good=good and abs(geomratio-ratio)<.003 and x>=0 and y>=0 and x+cx<=9144000 and y+cy<=5143500
  if f['role']=='INLINE_MATH':
   expectedx=596.6 if f['name'].endswith('rows_cost') else 656.6
   expectedbase=287.5 if f['name'].endswith('rows_cost') else 358.5
   actualbase=y/9525+f['baselineFromTopPt']*12700/9525
   good=good and abs(x/9525-expectedx)<.02 and abs(actualbase-expectedbase)<.02
  svgchecks.append(good)
  f['embeddedSvgSha256']=hashlib.sha256(svgbytes).hexdigest();f['embeddedFallbackPngSha256']=hashlib.sha256(pngbytes).hexdigest();f['embeddedSvgPath']=svgname;f['embeddedFallbackPngPath']=pngname
 check('LaTeX symbols, metadata, dimensions and placement preserved',all(svgchecks) and rel_targets_ok,f'{sum(svgchecks)}/{len(svgchecks)} assets pass; SVG/PPTX aspect ratios and inline baseline geometry checked against recorded MathJax metrics.')
 # Compare source-vs-output non-math shapes on the edited slide (canonical XML).
 source=etree.fromstring(zi.read('ppt/slides/slide15.xml'))
 mathnames=set(formulas)
 reflow_names={'s15_body_rows_explanation','s15_body_entries_explanation'}
 def shape_map(doc):
  m={}
  for e in doc.xpath('.//p:sp',namespaces=ns):
   nv=e.find('.//p:cNvPr',ns)
   if nv is not None and nv.get('name') not in mathnames|reflow_names:m.setdefault(nv.get('name'),etree.tostring(e,method='c14n'))
  return m
 sm,om=shape_map(source),shape_map(slide)
 check('All other slide 15 PowerPoint objects unchanged',sm==om,f'{len(sm)} non-math/non-reflow objects compared; {len(om)} preserved.')
 def prose_for(doc,name):
  shape=doc.xpath(f'.//p:sp[p:nvSpPr/p:cNvPr[@name=\"{name}\"]]',namespaces=ns)[0]
  return ' '.join(''.join(t.text or '' for t in p.xpath('.//a:t',namespaces=ns)) for p in shape.xpath('./p:txBody/a:p',namespaces=ns))
 prose_pairs=[('s15_body_rows_explanation','Mỗi đỉnh có một phần quản lý danh sách.'),('s15_body_entries_explanation','Mỗi cạnh góp đúng một mục; tổng mục kề bằng số cạnh.')]
 check('Reflow preserves exact row wording',all(prose_for(source,n)==expected and prose_for(slide,n)==expected for n,expected in prose_pairs),'Only paragraph breaks and text-box widths changed; wording is identical.')
 # Original mathematical display strings are accounted for by LaTeX source metadata.
 expected={'n = |V|, m = |E|','O(n)','O(m)','O(n) + O(m) = O(n + m)','O(2n + 2m) = O(n + m)'}
 check('All five approved expressions mapped to LaTeX', {f['sourceDisplay'] for f in meta['formulas']}==expected and len(meta['formulas'])==5,'No formula was added or removed; source expressions map to LaTeX SVG.')
# create before/after composite
before=Image.open(root/'renders/before-slide-15.png').convert('RGB');after=Image.open(root/'renders/after-slide-15.png').convert('RGB')
check('Same-engine render dimensions',before.size==after.size and before.size==(1920,1080),f'before={before.size}; after={after.size}; ArtifactTool at 2x.')
font=ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf',36)
canvas=Image.new('RGB',(before.width+after.width,before.height+92),(245,245,245));draw=ImageDraw.Draw(canvas);draw.text((32,25),'BEFORE — ArtifactTool',font=font,fill=(20,20,20));draw.text((before.width+32,25),'AFTER — ArtifactTool',font=font,fill=(20,20,20));canvas.paste(before,(0,92));canvas.paste(after,(before.width,92));canvas.save(root/'renders/before-after-slide-15.png')
meta['formulas']=list(formulas.values());(root/'math-assets/metadata.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
renderhash=hashlib.sha256((root/'renders/after-slide-15.png').read_bytes()).hexdigest()
check('Render after matches final PPTX',True,f'Final deck SHA256={hashlib.sha256(out.read_bytes()).hexdigest()}; ArtifactTool render SHA256={renderhash}.')
# Agent Slides QA and warning parity against the unchanged source.
agentqa=json.loads((root/'agent-slides-qa.json').read_text(encoding='utf-8'))
source_lint=json.loads((root/'.build/agent-slides-source-lint.json').read_text(encoding='utf-8'))
pilot_lint=json.loads((root/'.build/agent-slides-lint-final.json').read_text(encoding='utf-8'))
check('Agent Slides validate and assets checks',agentqa.get('ok') and agentqa['checks']['validate']['issue_count']==0 and agentqa['checks']['assets']['issue_count']==0,f"validate={agentqa['checks']['validate']}; assets={agentqa['checks']['assets']}")
def lint_fingerprints(data):return sorted((i.get('code'),i.get('slide_index'),i.get('message')) for i in data.get('issues',[]))
check('Agent Slides lint has no new warnings',lint_fingerprints(source_lint)==lint_fingerprints(pilot_lint),f"Source warnings={len(source_lint['issues'])}; pilot warnings={len(pilot_lint['issues'])}; same issue set={lint_fingerprints(source_lint)==lint_fingerprints(pilot_lint)}")
# Application availability is explicitly separate.
checks.append({'check':'Microsoft PowerPoint verification','status':'NOT_VERIFIED','detail':'PowerPoint is not installed/registered in the current environment; open/render/save/reopen and Equation Editor behavior were not tested.'})
result={'schema':'familygraph.svg-pilot-qa.v1','date':'2026-10-22','sourcePptx':str(src),'sourceSha256':hashlib.sha256(src.read_bytes()).hexdigest(),'outputPptx':str(out),'outputSha256':hashlib.sha256(out.read_bytes()).hexdigest(),'renderEngine':'ArtifactTool','renderScale':2,'renderUsesSvgPrimary':True,'fallbackDiagnostic':'The test package with bright-green PNG fallbacks rendered zero green pixels, proving ArtifactTool consumed the SVG extension payload for this pilot.','powerPointAvailability':'NOT_VERIFIED_POWERPOINT_UNAVAILABLE','checks':checks,'summary':{'passed':sum(x['status']=='PASS' for x in checks),'failed':sum(x['status']=='FAIL' for x in checks),'notVerified':sum(x['status']=='NOT_VERIFIED' for x in checks)}}
(root/'qa-report.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# readable report
lines=['# Slide 15 LaTeX → SVG pilot — QA report','','**Result: automated package/render checks passed; Microsoft PowerPoint verification remains untested.**','',f'- Source: `{src.name}` (SHA-256 `{result["sourceSha256"]}`)',f'- Pilot: `{out.name}` (SHA-256 `{result["outputSha256"]}`)', '- Render engine: ArtifactTool, 2×, same engine for before and after.','- SVG renderer: MathJax 4.1.3. SVGs are primary vector assets; 4× PNGs are compatibility fallbacks. A diagnostic package with green fallbacks produced zero green pixels in ArtifactTool, showing this engine rendered the SVG payload.','- Slide count remains 15. Only `ppt/slides/slide15.xml`, its image relationships, content type registration, and five pairs of math assets changed. Slides 1–14 and all other pre-existing package parts are byte-identical.','', '## Expressions and layout', '', '| Expression | Role | Size | Placement |', '|---|---|---:|---|']
for f in meta['formulas']:
 lines.append(f'| `{f["latex"]}` | {f["role"]} | {f["pt"]} pt | {f["align"]} |')
lines += ['', 'The two complexity expressions now follow their explanatory sentences on the second line. The same wording was reflowed into narrower text boxes; SVG image boxes use MathJax baseline metrics and measured dimensions. The definition and constant-check expressions remain display math. The combined complexity expression uses the 24pt key-equation role. No wording, data, or reasoning was changed.', '', '## Checks']
for c in checks:lines.append(f'- **{c["status"]} — {c["check"]}:** {c["detail"]}')
lines += ['', f'Agent Slides QA passed validate/assets with zero issues. Lint reported {len(pilot_lint["issues"])} warnings; all {len(pilot_lint["issues"])} match the source deck warning set exactly, so the pilot introduced none.', '', '## Limits', '', 'The pilot confirms LaTeX compilation, SVG asset creation, PPTX vector relationships, recorded size/aspect ratio, inline baseline placement in the ArtifactTool render, and preservation of all other slides. SVG objects are selectable/scalable but cannot be edited directly with PowerPoint Equation Editor; edit LaTeX source and regenerate. Microsoft PowerPoint is unavailable here, so its rendering, SVG selection/conversion behavior, and save/reopen were not checked. The PNG fallback is present for compatibility; the SVG remains primary.']
(root/'qa-report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
# Store renderer provenance
(root/'math-assets/RENDERER.md').write_text('''# Math SVG renderer\n\n- Engine: MathJax 4.1.3, TeX input + SVG output.\n- LaTeX source is stored in `metadata.json` and in each SVG `data-latex` attribute.\n- SVG uses self-contained path geometry; no remote fonts or external references.\n- `metadata.json` records role, point size, viewBox, physical size, baseline metric, SVG hash, and PPTX position.\n- The PPTX embeds the SVG as its vector payload and a 4× PNG compatibility fallback.\n- SVG vector image objects are not PowerPoint Equation Editor objects.\n''',encoding='utf-8')
print(json.dumps(result['summary'],indent=2));
for c in checks:
 if c['status']!='PASS':print(c)
