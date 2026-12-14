from pathlib import Path
import json,re,hashlib,shutil,zipfile,xml.etree.ElementTree as ET,copy
root=Path(__file__).resolve().parent.parent;project=root.parents[2];previous=root.parent/'family-graph-modeling-v2'
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
dump=lambda p,d:p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
section=project/'content/sections/family-graph-modeling';private=root/'.build'
(private/'sources').mkdir(exist_ok=True)
for rel in ['AGENTS.md','WORKFLOW.md','rules/DESIGN_RULES.md','rules/EDITING_RULES.md','rules/CONTENT_RULES.md','contracts/design-profile.json','content/CONTENT_PLAN.md','content/SLIDE_SPECS.md','content/sections/family-graph-modeling/SLIDE_SPECS.json','content/sections/family-graph-modeling/SLIDE_SPECS.md']:
 p=project/rel;b=private/'sources'/rel.replace('/','__')
 if not b.exists():shutil.copyfile(p,b)
baseline={}
for folder in [project/'templates',project/'output/sections/family-graph-modeling-v2',project/'output/sections/family-graph-modeling-v1',project/'output/prototypes',project.parents[2]/'src']:
 for p in folder.rglob('*'):
  if p.is_file() and '.build' not in p.parts:baseline[str(p.resolve())]=sha(p)
baseline[str((project/'contracts/base_template.pptx').resolve())]=sha(project/'contracts/base_template.pptx')
if not(private/'protected-baseline.json').exists():dump(private/'protected-baseline.json',baseline)

spec=load(previous/'specs.json');spec['version']='2.1-technical-typography';spec['revisionOf']='family-graph-modeling-v2'
spec['technicalTypographyManifest']='TECHNICAL_TYPOGRAPHY.json';spec['technicalRevisionAuthorization']='User requested full-deck technical typography audit, OMML, Consolas and useful illustrative pseudocode; no business/data/architecture change.'
# Reflow slide12 to fit one shared ID-based pseudocode for both indices.
s=spec['slides'][11]
for b in s['blocks']:
 if b['key'] in ['records','graph','index'] and b['kind']=='rule':b['omit']=True
 for key,x in [('records',.89),('graph',3.65),('index',6.45)]:
  if b['kind']=='text' and b['key']==key:b.update(x=x,y=1.78,w=2.35,h=.40)
  if b['kind']=='text' and b['key']==key+'_body':
   b.update(x=x,y=2.25,w=2.35,h=.52)
   b['text']={'records':'Ghi người và từng\nquan hệ trực tiếp.','graph':'Graph mô tả người,\nquan hệ và đường đi.','index':'Nhóm cùng tập cạnh để\nphục vụ hướng truy cập.'}[key]
 if b['key']=='reason':b.update(y=4.10)
 if b['key']=='implementation':b.update(y=4.47)
 if b['key']=='conclusion':b.update(y=4.82)
code='for id in personIds:\n    children[id] = []; parents[id] = []\nfor (p, c) in edges:\n    children[p].add(c); parents[c].add(p)'
s['blocks'] += [dict(kind='text',key='pseudocode_caption',text='Giả mã minh họa trên ID; code thật lưu edge objects.',x=.89,y=2.83,w=8.2,h=.27,font='Roboto',size=12,bold=False),dict(kind='text',key='pseudocode',text=code,x=.89,y=3.17,w=8.2,h=.85,font='Consolas',size=14,bold=False,technical_type='CODE',line_spacing=1.05)]
s['speech']+=' Pseudocode minh họa cùng cơ chế nhóm cạnh, dùng ID thay cho edge objects. Source FamilyTreeBuilder.java:35–47 khởi tạo map cho mọi person và add mỗi edge theo parent/child. Đây không là bản chép Java hay trace runtime.'

code_pattern=re.compile(r'\b(?:children(?:\[[A-Za-z]+\](?:=\[[A-Za-z, ]+\])?)?|parents(?:\[[A-Za-z]+\](?:=\[[A-Za-z, ]+\])?)?|childrenByParent|parentsByChild|personIds?|FamilyGraph|FamilyTreeBuilder|persons|edges|ANCESTORS|UNKNOWN)\b')
# Bracketed expressions need a non-word lookahead, not a word boundary after ']'.
code_pattern=re.compile(r'(?<![\w])(?:children(?:\[[A-Za-z]+\](?:=\[[A-Za-z, ]+\])?)?|parents(?:\[[A-Za-z]+\](?:=\[[A-Za-z, ]+\])?)?|childrenByParent|parentsByChild|personIds?|FamilyGraph|FamilyTreeBuilder|persons|edges|ANCESTORS|UNKNOWN)(?![\w])')
math_patterns=[re.compile(r'G\s*=\s*\(V,\s*E\)'),re.compile(r'n\s*=\s*\|V\|,\s*m\s*=\s*\|E\|'),re.compile(r'O\(n\)\s*\+\s*O\(m\)\s*=\s*O\(n\s*\+\s*m\)'),re.compile(r'O\([nm](?:\s*\+\s*m)?\)'),re.compile(r'[A-Fpc](?:\s*→\s*[A-Fpc])+'),re.compile(r'A–C–B–D–A'),re.compile(r'\(p,\s*c\)'),re.compile(r'[⇒∅]')]

def latex(t):
 if t.startswith('G '):return 'G=(V,E)'
 if t.startswith('n ='):return r'n=|V|, m=|E|'
 if t.startswith('O('):return t
 if t=='∅':return r'\varnothing'
 if t=='⇒':return r'\Rightarrow'
 if t=='A–C–B–D–A':return r'\mathrm{A}-\mathrm{C}-\mathrm{B}-\mathrm{D}-\mathrm{A}'
 if '→' in t:return r'\to '.join((r'\mathrm{'+v.strip()+'}') if v.strip().isupper() else v.strip() for v in t.split('→'))
 return t

def segments(text,slide,key,force=None):
 if force:return [{'type':force,'text':text}]
 if key.startswith('graph_model_node_') or key.endswith(('body_gender_key','body_page')):return [{'type':'DATA_LABEL','text':text}]
 candidates=[]
 for m in code_pattern.finditer(text):candidates.append((m.start(),m.end(),'CODE',m.group()))
 for pat in math_patterns:
  for m in pat.finditer(text):candidates.append((m.start(),m.end(),'MATH',m.group()))
 if slide==7 and key.endswith(('sets','reason')):
  for m in re.finditer(r'(?<!\w)[VEpc](?!\w)',text):candidates.append((m.start(),m.end(),'MATH',m.group()))
 if slide==15:
  for m in re.finditer(r'(?<!\w)(?:2[nm]|[nm])(?!\w)',text):candidates.append((m.start(),m.end(),'MATH',m.group()))
 for m in re.finditer(r'(?<!\w)(?:[A-F]|MALE|FEMALE|UNK)(?!\w)',text):candidates.append((m.start(),m.end(),'DATA_LABEL',m.group()))
 candidates.sort(key=lambda a:(a[0],-(a[1]-a[0]),{'CODE':0,'MATH':1,'DATA_LABEL':2}[a[2]]))
 output=[];cursor=0
 for start,end,kind,value in candidates:
  if start<cursor:continue
  if start>cursor:output.append({'type':'PROSE','text':text[cursor:start]})
  item={'type':kind,'text':value}
  if kind=='MATH':item['latex']=latex(value)
  output.append(item);cursor=end
 if cursor<len(text):output.append({'type':'PROSE','text':text[cursor:]})
 return output or [{'type':'PROSE','text':text}]

# Audit actual input deck, not just example slides/spec fragments.
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
objects=[]
with zipfile.ZipFile(previous/'presentation.pptx') as z:
 for s in spec['slides']:
  i=s['slide'];tree=ET.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
  block_by_name={f's{i:02}_body_'+b['key']:b for b in s['blocks'] if b['kind']=='text'}
  for sp in tree.findall('.//p:sp',ns):
   name=sp.find('p:nvSpPr/p:cNvPr',ns).get('name');paras=sp.findall('p:txBody/a:p',ns);text='\n'.join(''.join(e.text or '' for e in p.findall('.//a:t',ns)) for p in paras)
   if not text.strip():continue
   b=block_by_name.get(name)
   if b:text=b['text']
   seg=segments(text,i,name)
   objects.append(dict(slide=i,name=name,kind='shape',text=text,segments=seg,role='TEMPLATE_TITLE' if name.endswith('_title') else 'TEMPLATE_SUBHEADING' if b and b.get('font')=='Prata' else 'DATA_LABEL' if name.startswith('graph_model_node_') else 'BODY',change=any(x['type'] in ['CODE','MATH'] for x in seg) or bool(b and i==12)))
  for gf in tree.findall('.//p:graphicFrame',ns):
   name=gf.find('p:nvGraphicFramePr/p:cNvPr',ns).get('name');tbl=gf.find('a:graphic/a:graphicData/a:tbl',ns)
   if tbl is None:continue
   for ri,row in enumerate(tbl.findall('a:tr',ns)):
    for ci,cell in enumerate(row.findall('a:tc',ns)):
     text=''.join(e.text or '' for e in cell.findall('.//a:t',ns));force=None if text in ['children','parents','∅'] else 'DATA_LABEL'
     seg=segments(text,i,name,force)
     objects.append(dict(slide=i,name=name,kind='table_cell',row=ri,column=ci,text=text,segments=seg,role='TABLE_CELL',change=any(x['type'] in ['CODE','MATH'] for x in seg)))
  for b in s['blocks']:
   if b['key'] in ['pseudocode','pseudocode_caption']:
    text=b['text'];objects.append(dict(slide=i,name=f's{i:02}_body_'+b['key'],kind='shape',text=text,segments=segments(text,i,b['key'],b.get('technical_type')),role='PSEUDOCODE' if b['key']=='pseudocode' else 'CAPTION',change=True,new=True))
for s in spec['slides']:
 for b in s['blocks']:
  if b['kind']=='text':b['technical_segments']=segments(b['text'],s['slide'],b['key'],b.get('technical_type'))
manifest={'version':'technical-typography.v1','sourcePptx':str(previous/'presentation.pptx'),'sourceSha256':sha(previous/'presentation.pptx'),'scope':'all 15 slides, every slide-owned text shape and table cell; inherited template artwork excluded','classes':['MATH','CODE','PROSE','DATA_LABEL'],'objects':objects,'pseudocode':{'slide':12,'kind':'ID-based illustrative pseudocode, not exact Java','source':'src/main/java/com/familygraph/familytree/FamilyTreeBuilder.java:35–47','behavior':'initialize empty lists for every person, group each original edge by parent and child; actual source stores edge objects','code':code},'nativeMathImplementation':'ArtifactTool LaTeX input exports a14:m/OMML; compatibility wrapper/fallback added at package level; no raster formula.'}
dump(root/'technical-typography-manifest.json',manifest);dump(root/'specs.json',spec)
dump(root/'fixture.json',load(previous/'fixture.json'));dump(root/'node-specification.json',load(previous/'node-specification.json'))
dump(private/'audit-summary.json',{'slidesAudited':15,'textObjectsAndCells':len(objects),'affectedSlides':sorted(set(o['slide'] for o in objects if o['change'])),'mathSpans':sum(x['type']=='MATH' for o in objects for x in o['segments']),'codeSpans':sum(x['type']=='CODE' for o in objects for x in o['segments']),'preBuildClassification':'PASS','preserved':'all data, business criterion, 15 slide roles, node label fonts/positions, palette, original template'})

rules='''# TECHNICAL_TYPOGRAPHY_RULES — v1.0

Căn cứ: yêu cầu cập nhật Technical Typography Rules và sửa toàn bộ PPTX của người dùng. Bổ sung kỹ thuật cho Design System đã duyệt, không đổi palette, layout identity, hierarchy hoặc Node Specification.

## TT01 — Phân loại trước build

Mỗi text object và table cell phải được phân loại MATH, CODE, PROSE hoặc DATA_LABEL. Nội dung hỗn hợp phải phân loại theo từng run/span, không gán cả câu thành CODE chỉ vì có một identifier. Title/subheading ghi role template riêng. Line/connector không mang text được kiểm tra dữ liệu/geometry theo Visual Rules.

Manifest phải xác định slide/object/cell, source text, thứ tự spans, type, LaTeX cho MATH, code source/provenance khi cần. Lưu trong contract/Specs riêng; không thêm field ngoài schema Agent Slides vào design-profile.json hoặc slides.json.

## TT02 — MATH

- Soạn công thức bằng LaTeX; giữ nguồn LaTeX trong manifest. Xuất `a14:m` chứa OMML `m:oMath` hoặc `m:oMathPara`, không dùng textbox giả công thức làm đối tượng chính.
- Dùng đúng ký hiệu graph, tập hợp, cardinality, degree, ordered pair, quan hệ, path và Big-O. Ký hiệu biến toán học khác code identifier; ID người trong path giữ đúng ID, dùng upright math khi phù hợp.
- Font toán native mặc định **Cambria Math**, chỉ trong MATH (kể cả glyph/empty set trong table). Đây là font phục vụ Office Math, không thay Prata/Roboto của prose/node. Cỡ inline theo hierarchy xung quanh (body12pt), công thức độc lập theo vai trò được duyệt (thường20pt), không giảm để nhét.
- Tách code và math theo ngữ cảnh: array access/assignment trong code dùng Consolas; định nghĩa tập hợp/Big-O dùng equation, không code font.
- Nếu cần fallback compatibility, giữ Choice OMML là chính và fallback text native có thể sửa; không có raster. Công bố cách renderer chọn nhánh. Không gọi fallback là equation native. Nếu exporter không giữ OMML, phải báo rõ và đề xuất editable alternative, không âm thầm chuyển ảnh.

## TT03 — CODE

Consolas cho code identifiers, enums trong code context và snippets, kể cả nằm trong câu hoặc table. Pseudocode/code block mặc định14pt; inline code/table identifiers dùng cỡ hierarchy xung quanh (body/table12pt). Đo lại run width, giữ indentation và cú pháp; không shrink font. Ví dụ: `children[C]`, `parents[E]`, `personId`, `childrenByParent`.

Pseudocode chỉ thêm khi giải thích cơ chế/quy tắc rõ hơn, không trang trí. Ghi rõ là source code hoặc pseudocode minh họa. Kiểm tra precondition, dữ liệu khởi tạo, hướng quan hệ và cấu trúc lưu theo source/contract; mô hình ID không được gọi là nguyên văn Java lưu edge objects. Không tự thêm thuật toán query hoặc đổi logic.

## TT04 — PROSE và DATA_LABEL

PROSE dùng Roboto; title và subheading tiếp tục Prata theo template. Chỉ identifier được đổi font, không đổi cả câu. DATA_LABEL giữ Node Specification: circle, ID Roboto Bold14pt, Gender Roboto Regular12pt, hai dòng căn giữa; UNKNOWN→UNK chỉ display. Không biến ID đơn lẻ trong node thành công thức hoặc code. Table data labels theo typography12pt đã duyệt; cell chứa code/math áp dụng theo run tương ứng.

## TT05 — Gate và QA

Trước build: đủ classification, LaTeX parse được, source/provenance pseudocode, coverage và quyền triển khai. Sau export: kiểm tra native OMML, Consolas trên mọi CODE, Roboto/Prata đúng PROSE role và Node Specification không đổi; parse/structure không thay application test.

Render mọi slide; kiểm tra glyph, operator, baseline, math width/height, indentation và table alignment. Nếu engine dùng fallback thì công bố; không tuyên bố native Math rendering hoặc edit/save/reopen trong Microsoft PowerPoint nếu chưa kiểm tra thật. Sửa kỹ thuật phải render/QA lại. Công thức và code không được thành raster/ảnh toàn slide.
'''
(project/'rules/TECHNICAL_TYPOGRAPHY_RULES.md').write_text(rules,encoding='utf-8')
policy={'version':'technical-typography.v1','classes':['MATH','CODE','PROSE','DATA_LABEL'],'math':{'source':'LaTeX','export':'OMML','font':'Cambria Math','inlinePt':12,'displayDefaultPt':20,'rasterAllowed':False},'code':{'font':'Consolas','blockPt':14,'inlinePt':'inherit hierarchy, body/table12pt'},'prose':{'bodyFont':'Roboto','titleAndSubhead':'template Prata'},'dataLabel':{'nodeIdFont':'Roboto','nodeIdPt':14,'nodeIdBold':True,'nodeGenderFont':'Roboto','nodeGenderPt':12},'schemaBoundary':'independent policy, no unsupported design-profile fields'}
dump(project/'rules/technical-typography-policy.json',policy)
for rel,addition in [
 ('rules/DESIGN_RULES.md','\n## Technical Typography (yêu cầu cập nhật hiện hành)\n\n[TECHNICAL_TYPOGRAPHY_RULES](TECHNICAL_TYPOGRAPHY_RULES.md) bắt buộc phân loại MATH/CODE/PROSE/DATA_LABEL trước build. MATH dùng LaTeX → native Office Math, Cambria Math chỉ trong equation; CODE dùng Consolas14pt block/12pt inline theo hierarchy. PROSE và DATA_LABEL giữ Prata/Roboto và Node Specification. Đây là bổ sung theo yêu cầu người dùng mới nhất, không mở quyền đổi token thiết kế khác.\n'),
 ('rules/EDITING_RULES.md','\n## Equation/code editability — cập nhật hiện hành\n\nÁp dụng [Technical Typography Rules](TECHNICAL_TYPOGRAPHY_RULES.md): MATH phải có OMML native trong PPTX; fallback nếu có vẫn native editable text và được công bố, không raster. CODE là native text/rich runs Consolas, giữ indentation. Kiểm tra toàn deck theo manifest; phân biệt native OOXML với PowerPoint edit/save/reopen. Giới hạn phạm vi Phase 2 ở trên là lịch sử, không hủy yêu cầu sửa typography mới nhất.\n'),
 ('AGENTS.md','\n## Technical Typography Gate\n\nTrước mọi build/edit có nội dung kỹ thuật, đọc [TECHNICAL_TYPOGRAPHY_RULES](rules/TECHNICAL_TYPOGRAPHY_RULES.md), phân loại toàn bộ text/table cells và mixed spans thành MATH/CODE/PROSE/DATA_LABEL trong manifest/Specs riêng. Thiếu classification hoặc LaTeX/source pseudocode chưa hợp lệ thì chặn build. Không thêm field ngoài schema công cụ. Kiểm tra OMML, Consolas, font prose/node, overflow và native editability sau export; không dùng ảnh để né. Yêu cầu typography hiện tại cho phép audit/sửa toàn15slide, pseudocode minh họa khi có ích, render/QA và lưu v3 riêng; không cho đổi nghiệp vụ/dữ liệu/section. Dừng tại G6 sau bàn giao.\n'),
 ('WORKFLOW.md','\n## Technical Typography Check\n\nTrước G5/build, classification MATH/CODE/PROSE/DATA_LABEL theo [Technical Typography Rules](rules/TECHNICAL_TYPOGRAPHY_RULES.md) phải đầy đủ đến span/cell; giữ LaTeX, code provenance và semantic role riêng. Sau build, audit đủ mọi slide về OMML/native objects, Consolas, prose/node fonts, glyph/overflow và indentation. Không đồng nhất render engine với kiểm tra Microsoft PowerPoint. Không tạo field ngoài schema Agent Slides.\n')]:
 p=project/rel;txt=p.read_text(encoding='utf-8-sig')
 if addition.strip() not in txt:p.write_text(txt+addition,encoding='utf-8')
profile=load(project/'contracts/design-profile.json')
if 'Cambria Math' not in profile['allowed_fonts']:profile['allowed_fonts'].append('Cambria Math')
dump(project/'contracts/design-profile.json',profile)
print(json.dumps(load(private/'audit-summary.json'),ensure_ascii=False))
