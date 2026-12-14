from pathlib import Path
import json,hashlib,shutil,re,zipfile,xml.etree.ElementTree as ET
from PIL import Image,ImageOps,ImageDraw,ImageFont
root=Path(__file__).resolve().parent.parent;project=root.parents[2]
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
dump=lambda p,d:p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
build=load(root/'.build/current-build.json');stage=root/'.build'/build['revision']
spec=load(root/'specs.json');frames=load(root/'slide-list.json')['frames'];section=project/'content/sections/family-graph-modeling'
check=load(stage/'package-validation.json');fit=load(stage/'text-fit.json');receipt=load(stage/'finalizer-validation.json');lint=load(stage/'lint.json')
assert check['ok'] and fit['ok'] and load(root/'content-coverage.postbuild.json')['status']=='PASS'
assert not receipt['presentationLayout']['findings'] and not receipt['presentationLayout']['warnings']
assert load(stage/'agent-slides-qa.json')['ok']
shutil.copyfile(build['pptx'],root/'presentation.pptx')
(root/'renders').mkdir(exist_ok=True)
for p in Path(build['renderDir']).glob('*.png'):shutil.copyfile(p,root/'renders'/p.name)
for name in ['package-validation.json','text-fit.json','finalizer-validation.json','agent-slides-qa.json','lint.json']:
 shutil.copyfile(stage/name,root/name)

# Preserve lint observations and trace the flagged rectangle pairs; no profile suppression.
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
pairs=[]
with zipfile.ZipFile(root/'presentation.pptx') as z:
 for frame in frames:
  tree=ET.fromstring(z.read(f'ppt/slides/slide{frame["slide"]}.xml'));boxes=[]
  for el in tree.find('p:cSld/p:spTree',ns):
   if el.tag.split('}')[-1] not in ['sp','cxnSp','graphicFrame']:continue
   nv=el.find('.//p:cNvPr',ns);tf=el.find('p:spPr/a:xfrm',ns) if el.tag.endswith('sp') or el.tag.endswith('cxnSp') else el.find('p:xfrm',ns)
   if tf is None:continue
   off=tf.find('a:off',ns);ext=tf.find('a:ext',ns)
   x,y,w,h=[int(v) for v in [off.get('x'),off.get('y'),ext.get('cx'),ext.get('cy')]]
   if w*h:boxes.append((nv.get('name'),x,y,w,h))
  for ix,a in enumerate(boxes):
   for b in boxes[ix+1:]:
    iw=min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]);ih=min(a[2]+a[4],b[2]+b[4])-max(a[2],b[2])
    if iw>0 and ih>0 and (ratio:=iw*ih/min(a[3]*a[4],b[3]*b[4]))>.2:
     pairs.append(dict(slide=frame['slide'],first=a[0],second=b[0],boundingBoxRatio=ratio))
dump(root/'lint-review.json',{'originalWarningCount':lint['issue_count'],'issues':lint['issues'],'rectanglePairs':pairs,'disposition':'Reviewed, retained with explanation, not silently suppressed. Seven graph-slide warnings are connector bounding rectangles intersecting; slide10 also crosses the E→A bounding rectangle. Lines themselves clear unrelated nodes by separate geometric checks. Three editorial text-slide imbalance warnings (1,4,7) match intended left-to-right reading hierarchy. Render inspection confirms no text occlusion. No decoration added to satisfy a heuristic.','engineFontMetadataWarning':'Template-embedded Roboto/Open Sans EOT naming/weight mismatch diagnostics retained; slide-owned font policy observes only Prata/Roboto; Microsoft PowerPoint font rendering remains unverified.'})

font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
thumbW,thumbH=480,270;sheet=Image.new('RGB',(thumbW*3,300*5),'#E1E5EE');draw=ImageDraw.Draw(sheet)
for i,s in enumerate(spec['slides']):
 im=Image.open(root/'renders'/f'slide-{i+1:02}.png').convert('RGB');im.thumbnail((thumbW,thumbH),Image.Resampling.LANCZOS)
 x=(i%3)*thumbW;y=(i//3)*300;sheet.paste(im,(x,y));draw.text((x+9,y+274),f'{i+1:02}   {s["slide_id"]}   {s["slide_type"]}',font=font,fill='black')
sheet.save(root/'preview.png')

# Record final exact Specs and their coverage, including technical fixes.
norm=lambda t:re.sub(r'\s+',' ',t).strip()
pre=[]
for s in spec['slides']:
 visible=norm(' '.join([s['title'],s['subtitle']]+[b.get('text','') for b in s['blocks']]))
 for field,t in s['logic'].items():pre.append(dict(slide_id=s['slide_id'],field=field,passed=norm(t) in visible))
assert all(x['passed'] for x in pre)
for p in [root/'content-coverage.prebuild.json',section/'CONTENT_COVERAGE.prebuild.json']:
 d=load(p);d['specsSha256']=sha(root/'specs.json');d['finalTechnicalRevalidation']=pre;d['originalPreBuildResult']='PASS before first authoring; geometry-only corrections retained text/knowledge and were revalidated';dump(p,d)
post=load(root/'content-coverage.postbuild.json');post['pptxSha256']=sha(root/'presentation.pptx');post['specsSha256']=sha(root/'specs.json');dump(root/'content-coverage.postbuild.json',post);dump(section/'CONTENT_COVERAGE.postbuild.json',post)
architecture=load(section/'SLIDE_ARCHITECTURE.json')
for a,s in zip(architecture['slides'],spec['slides']):
 visual=[b for b in s['blocks'] if b['kind'] in ['table','graph']]
 a['visual_support']=[{'kind':b['kind'],'key':b['key'],'data':b.get('values',b.get('edges'))} for b in visual] or [{'kind':'none','reason':'CONTENT: definition, argument, comparison or counting is itself the evidence; no decorative diagram required.'}]
 a['narrative_role']=s['step']+': '+s['goal']
 a['grouping_rationale']='One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.'
 a['speech_supplement']=s['speech']
dump(section/'SLIDE_ARCHITECTURE.json',architecture)
arch=['# Content–Visual Architecture v2','','G1–G4: người dùng đã duyệt; Specs và thực thi theo ủy quyền. Kiến thức/visual được phân bổ trước Specs. Không dùng Storyboard làm danh sách physical slides.','']
for a in architecture['slides']:
 arch += [f'## {a["slide"]:02} — {a["slide_id"]} — {a["slide_type"]}','',f'**Thông điệp:** {a["title"]}','']
 arch += [f'- **{k}:** {v.replace(chr(10)," / ")}' for k,v in a['logic'].items()]
 arch += ['','**Visual:** '+', '.join(v['kind']+':'+v.get('key','nội dung tự mang lập luận') for v in a['visual_support']),'','**Vai trò narrative:** '+a['narrative_role'],'','**Nhóm/tách:** '+a['grouping_rationale'],'','**Coverage:** '+', '.join(a['knowledge_ids']),'']
(section/'SLIDE_ARCHITECTURE.md').write_text('\n'.join(arch),encoding='utf-8')

rows=['# Danh sách slide và mục tiêu','','| # | ID | Vai trò | Nhiệm vụ truyền đạt |','|---|---|---|---|']
rows += [f'| {s["slide"]:02} | {s["slide_id"]} | {s["slide_type"]} | {s["goal"]} |' for s in spec['slides']]
rows += ['','15 nhiệm vụ slide: 6 CONTENT, 8 HYBRID, 1 VISUALIZATION. Đây là kết quả phân tích, không là quota. Không thêm trang cho mỗi reveal. Kiến thức và lý do cốt lõi trên slide; notes chỉ bổ sung.','']
(root/'slide-list.md').write_text('\n'.join(rows),encoding='utf-8')
review={'status':'PASS_WITH_DOCUMENTED_LIMITATIONS','reviewer':'agent under user delegation; awaiting user delivery review','slides':[{ 'slide':s['slide'],'slide_id':s['slide_id'],'result':'PASS','content_task':s['goal'],'checks':['Vietnamese text and Prata/Roboto hierarchy readable','Content/reasoning matches G4 task','Graph/table truth and semantic labels consistent when present','No observed clipping or unintended text overlap']} for s in spec['slides']],'finalRenderIdentity':'13 final PNGs byte-identical to individually inspected r1; slides6/14 re-inspected from final r3. All15 re-rendered from final PPTX; all15 identical to r2 except nonvisual shape naming changes. See .build/r3/render-comparison.json.','templateReference':'Compared with contracts/slide_screenshots/slide_018.png (source TITLE_ONLY); white, black, Prata/Roboto hierarchy and inherited corner artwork preserved.','remainingWarnings':'10 heuristic lint warnings reviewed in lint-review.json; template embedded-font metadata diagnostics retained.','powerpointVerified':False}
dump(root/'visual-review.json',review)
qa={'ok':True,'status':'PASS_WITH_DOCUMENTED_LIMITATIONS','scope':'Family Graph Modeling v2 only; G6 Delivery Review','pptx':'presentation.pptx','pptxSha256':sha(root/'presentation.pptx'),'slides':15,'roles':{'CONTENT':6,'HYBRID':8,'VISUALIZATION':1},'counts':check['counts'],'preflight':'PASS','dryRun':'PASS','contentCoverage':'PASS','visualQuality':'PASS (agent review, not user approval)','nativeObjects':'PASS at OOXML structure level','packageChecks':check['checks'],'fontTextFitChecks':fit['checked'],'finalizerFindings':0,'finalizerWarnings':0,'agentSlides':load(stage/'agent-slides-qa.json'),'lintWarnings':lint['issue_count'],'limitations':['Microsoft PowerPoint unavailable; no edit/save/reopen or PowerPoint render verified.','ArtifactTool emits inherited embedded-font name/weight metadata warnings; final owned text uses requested Prata/Roboto.','Synthetic examples independently checked against edges and contract, not executed Java query outputs.','RelationshipChecker.java:37 returns early when genders match; this implementation condition remains outside the approved modeling/contract teaching scope. Source unchanged; no runtime equivalence asserted.'],'protectedBaselineFiles':1868,'gate':'G6 Delivery Review; stop after this section'}
dump(root/'qa-report.json',qa)
md=f'''# QA — Family Graph Modeling v2

**Kết quả: PASS, kèm giới hạn công bố bên dưới. Gate: G6 — Delivery Review.** Agent đã kiểm tra sản phẩm theo ủy quyền; chưa gọi đây là người dùng đã duyệt bản dựng.

## Sản phẩm và phạm vi

- [presentation.pptx](presentation.pptx): 15 slide, 6 CONTENT / 8 HYBRID / 1 VISUALIZATION; [preview](preview.png), [15 ảnh render](renders/), [danh sách slide](slide-list.md).
- Specs/G4 chính thức: [section artifacts](../../../content/sections/family-graph-modeling/SLIDE_SPECS.md). G4 quyết định nội dung/vai trò; G3 hướng dẫn visual. Không tạo slide từ từng highlight, không có cover hoặc nội dung section khác.
- Motivation → Problem Statement → Input/Output → Graph Modeling → ứng dụng → DAG/tree → adjacency/reverse index → bộ nhớ.
- Query2: kiểm tra hôn nhân cận huyết theo tiêu chí tổ tiên chung trong ba đời của project. Không chuyển thành kết luận pháp lý/y khoa tổng quát.
- SHA256: `{qa['pptxSha256']}`. Renders xuất từ đúng PPTX final, không từ mockup.

## Coverage và chất lượng truyền đạt

- [Pre-build coverage](content-coverage.prebuild.json): PASS trước authoring; tái kiểm tra sau sửa geometry.
- [Post-build coverage](content-coverage.postbuild.json): PASS trên text thực tế trong slide XML, không dùng notes để bù thiếu kiến thức; đủ16đơn vị kiến thức, 60đối chiếu message/core/reason/conclusion và các text block. Agent review định tính bổ sung vì hiện diện text không tự chứng minh chất lượng lập luận.
- Motivation có tiêu chí riêng: hai nhu cầu thực tế giả định, khó khăn ở nối quan hệ, lý do cần kết hợp đúng/phạm vi/căn cứ; xuất hiện trước IDs/graph.
- Problem Statement có tiêu chí riêng: cả hai mục tiêu nghiệp vụ và kết quả khác nhau được nêu trước model. Input/Output có phạm vi/tiêu chí; không đánh đồng tìm tổ tiên chung với mục tiêu nghiệp vụ cuối.
- CONTENT/HYBRID có giải thích nhìn thấy được. Phương pháp thay đổi theo định nghĩa, cơ chế nối records, so sánh, lập luận chu trình tổng quát và đếm đóng góp mỗi cạnh. Không layout bốn ô cố định. Không dùng trace thành công thay chứng minh.

## Kiểm tra kỹ thuật và visual

| Kiểm tra | Kết quả |
|---|---|
| Agent Slides preflight / schema dry-run / QA | PASS; preflight báo thiếu soffice tùy chọn, render dùng ArtifactTool |
| Native package/dữ liệu/geometry/coverage checks | {check['checks']} kiểm tra, 0 lỗi |
| Finalizer package và layout | 0 finding, 0 warning ở final r3 |
| Text fit với font thực tế | {fit['checked']} kiểm tra, 0 lỗi; không shrink font |
| Editable evidence | 42 circle nodes, 36 attached directed connectors, 6 native tables; toàn bộ text native, 0 slide-owned image |
| Node | Hai dòng Roboto ID14bold/Gender12; UNKNOWN→UNK chỉ display; padding đo thực tế; đường tròn không cố định một kích thước |
| Fixture/continuity | A–F, năm cạnh đúng; F giữ lại; node cùng tọa độ/EMU xuyên mọi graph |
| Counterexample | Chỉ slide10 thêm E→A, ghi rõ giả định; slide11 khôi phục năm cạnh gốc |
| Query evidence | Gia phả E: E,C,A,B và ba cạnh. E/D: A/B, bốn đường đi lên đúng cạnh; kết luận trong phạm vi project |
| children/parents | Hai bảng đủ A–F, mỗi bảng5mục quan hệ; arrow parent→child không đảo |
| Template | Master/layout/theme byte-identical base; template nguồn và toàn bộ1.868file baseline bảo toàn |
| Review visual | Đã xem từng slide; sửa khoảng cách dưới bảng6/14 rồi render lại; [chi tiết](visual-review.json) |

## Cảnh báo được giữ và giải thích

[Lint gốc](lint.json) có10warning, không phải10lỗi bắt buộc và không bị tắt trong profile:

- 7 `SHAPE_OVERLAP` trên các trang graph6,8,9,10,11,13,14: hộp bao connector chéo giao nhau; slide10 còn hộp bao E→A. [Đối chiếu từng cặp](lint-review.json). Nét thật không xuyên node không liên quan; endpoints/ports/direction được kiểm tra riêng; giao cắt không là junction. Không có text bị che trong render.
- 3 `VISUAL_IMBALANCE_RISK` trên CONTENT1,4,7: trọng lượng tập trung theo thứ tự đọc của bố cục chữ editorial. Review render xác nhận hierarchy rõ; không thêm hình trang trí để đổi điểm heuristic.
- ArtifactTool báo metadata EOT của font nhúng template (Roboto/Open Sans name/subfamily/weight mismatch). Font policy trên text slide chỉ thấy Prata/Roboto; đã kiểm tra glyph tiếng Việt trong render engine. Giữ nguyên nguồn template; chưa xác nhận cách PowerPoint xử lý metadata đó.

## Giới hạn kiểm chứng

- Máy không có ProgID `PowerPoint.Application`, không có soffice. Render bằng ArtifactTool từ file đã export/reimport. **Chưa mở, sửa, lưu hoặc mở lại trong Microsoft PowerPoint**; cần người dùng kiểm tra tương tác thực tế.
- Ví dụ và kết quả được kiểm tra toán học trên fixture/contract, không chạy Java để tạo output. Không gọi minh họa là trace runtime.
- Đối chiếu source tĩnh: `FamilyGraph.java:5–10` giữ lists; `FamilyTreeBuilder.java:35–47` dựng maps chứa edge objects; bảng ID trên slide là biểu diễn giải thích. `RelationshipChecker.java:37` có nhánh trả sớm khi cùng gender. Theo quyết định phạm vi đã thống nhất, không đưa điều kiện implementation đó thành định nghĩa modeling, không sửa source, không khẳng định tương đương runtime.
- Nguồn lý thuyết: [Princeton Directed Graphs](https://algs4.cs.princeton.edu/42digraph/), [Digraph API](https://algs4.cs.princeton.edu/code/javadoc/edu/princeton/cs/algs4/Digraph.html). Sources nằm trong notes của từng slide liên quan; kiến thức cốt lõi vẫn nằm trên slide.

## Đã sửa trong Build → Render → QA → Fix

R1: cảnh báo native-table bottom ở6/14. R2: đã sửa khoảng cách bằng geometry, không giảm font. QA bổ sung phát hiện tên shape footer trùng nhãn ví dụ ở15. R3: đổi tên shape theo semantic role, render lại đủ15; package/content checks đều PASS, không đổi dữ liệu hoặc nội dung.

## Điểm dừng

Review nội dung, trải nghiệm trình chiếu và thao tác native objects trong PowerPoint. Dừng tại G6; không tự phát triển phần tiếp theo. V1, prototype, final toàn bài và template không bị ghi đè.
'''
(root/'qa-report.md').write_text(md,encoding='utf-8')
(root/'README.md').write_text('''# Family Graph Modeling v2

G6 — Delivery Review. Bản dựng section theo G1–G4 được người dùng phê duyệt, G5→QA được ủy quyền; không toàn bài.

- [PowerPoint](presentation.pptx)
- [Preview toàn bộ](preview.png) · [Ảnh từng slide](renders/)
- [Danh sách và mục tiêu](slide-list.md)
- [QA và giới hạn kiểm chứng](qa-report.md)
- [Content Coverage](content-coverage.postbuild.json)
- [Specs](../../../content/sections/family-graph-modeling/SLIDE_SPECS.md)

15 slide có nội dung và lập luận hiển thị: 6 CONTENT,8 HYBRID,1 VISUALIZATION. Native text/circles/attached connectors/tables. Chưa kiểm chứng Microsoft PowerPoint edit/save/reopen. Ví dụ contract không là output chạy Java. V1 được giữ nguyên.
''',encoding='utf-8')
print(json.dumps({'ok':True,'presentation':str(root/'presentation.pptx'),'sha256':qa['pptxSha256'],'renders':15,'coverage':'PASS','packageChecks':check['checks'],'lintWarningsRetained':lint['issue_count']},ensure_ascii=False))
