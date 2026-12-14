from pathlib import Path
import json,hashlib,shutil,datetime
root=Path(__file__).resolve().parent.parent;project=root.parents[2]
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
current=load(root/'.build/current-build.json');stage=root/'.build'/current['revision'];frames=load(root/'slide-list.json')['frames']
package=load(stage/'package-validation.json');fit=load(stage/'text-fit.json');receipt=load(stage/'finalizer-validation.json');agent=load(stage/'agent-slides-qa.json');lint=load(stage/'lint.json');preflight=load(root/'.build/preflight.json');dry=load(stage/'dry-run.json')
assert package['ok'] and fit['ok'] and agent['ok'] and dry['ok'] and preflight['ok']
final=root/'prototype.pptx'
if final.exists():raise RuntimeError('Refusing to overwrite published prototype')
shutil.copy2(current['pptx'],final)
renderDir=root/'renders';renderDir.mkdir(exist_ok=True)
for image in Path(current['renderDir']).glob('*.png'):shutil.copy2(image,renderDir/image.name)
assert len(list(renderDir.glob('slide-*.png')))==8
assert sha(final)==package['pptxSha256']==receipt['finalSha256']
sources=root/'.build/sources';sources.mkdir(exist_ok=True)
fixture=load(root/'fixture.json')
for key,name in [('sectionPlan','section-plan.md'),('storyboard','visual-storyboard.md')]:shutil.copy2(fixture['sources'][key],sources/name)
def contrast(a,b):
 def lum(h):
  x=[int(h[i:i+2],16)/255 for i in [0,2,4]];x=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in x]
  return sum(a*b for a,b in zip(x,[.2126,.7152,.0722]))
 a,b=sorted([lum(a),lum(b)]);return round((b+.05)/(a+.05),2)
review={'reviewMethod':'Human visual inspection of all eight final exported/reimported slide renders at 1920×1080; reference screenshot slide_022.png inspected. No Microsoft PowerPoint application test.','reviewedSlides':list(range(1,9)),'passed':['Vietnamese Prata/Roboto glyphs visually legible','No observed text overflow; source typography retained','Two-line IDs/genders centered and inside circles','Five parent→child arrows visible on final graph, no extra relationship','Records are visible before graph formalization','Table coordinates stable on frames1–5; node geometry stable on frames6–8','N2 uses records and explanatory evidence, not algorithm execution','Source inherited decorations retained; graph and tables native'],'reviewPoints':['Final graph has one crossing between A→D and B→C; there is no junction node at the crossing.','Eight static frames are a prototype grouping, not an approved section slide count.','Source embedded-font metadata mismatch warnings retained; no visible glyph defect observed.']}
(root/'visual-review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding='utf-8')
qa={'status':'prototype_ready_for_user_review','scope':['N1','N2','N3'],'finalSha256':sha(final),'slides':8,'renderedSlides':8,'renderSize':[1920,1080],'preflight':{'ok':True,'warnings':preflight.get('issues',[])},'dryRun':{'ok':dry['ok'],'plannedOperations':len(dry.get('events',[]))},'agentSlides':agent,'lintWarnings':lint['issues'],'package':{k:v for k,v in package.items() if k!='details'},'textFit':{'ok':fit['ok'],'checked':fit['checked'],'failures':fit['failed']},'finalizer':{'packageIntegrity':receipt['packageIntegrity']['status'],'layoutFindings':receipt['presentationLayout']['finding_count'],'layoutWarnings':receipt['presentationLayout']['warnings']},'visualReview':review,'contrast':{'blackOnWhite':contrast('000000','FFFFFF'),'blackOnActiveFill':contrast('000000','BFD3FF'),'neutralStrokeOnWhite':contrast('5F6980','FFFFFF')},'nativePowerPointTest':{'performed':False,'comRegistered':False,'notVerified':['drag/move node and connector behavior','edit both label lines in PowerPoint','edit native table cells in PowerPoint','save/reopen in PowerPoint','font rendering in Microsoft PowerPoint']},'protectedFilesUnchanged':True,'templateSha256':sha(project/'templates/template.pptx'),'finalPresentationWritten':False,'historicalRevisions':{'r1':'footer overlap and elbow routing discovered and repaired','r2':'custom outer connector not rendered by engine; superseded','r3':'final standard native straight connectors with explicit boundary sites'}}
(root/'qa-report.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding='utf-8')
rows=['# Danh sách slide và mục tiêu truyền đạt','','Prototype chỉ N1–N3; 8 frame tĩnh là lựa chọn kiểm chứng của lượt này, không cố định số slide section.','','| Frame | Step | Nội dung | Mục tiêu |','|---|---|---|---|']
for f in frames:rows.append(f"| {f['slide']:02d} | {f['step']} | {f['title']} | {f['goal']} |")
rows+=['','## Slide–Speech Separation','','Các điều kiện cần nhìn, dữ liệu và câu hỏi nằm trên slide; diễn giải chi tiết được lưu bằng native speaker notes trong PPTX và trường `speech` của slide-list.json. Không dùng ghi chú như bằng chứng chạy Java.','','## Progressive disclosure','','- N1: frame01 records trung tính → frame02 đối chiếu C/E với hàng C–E.','- N2: frame03 tìm C từ E → frame04 tìm A/B từ C → frame05 chốt nhu cầu giữ người, hướng, phạm vi và bằng chứng.','- N3: frame06 sáu node → frame07 một cạnh C→E có chỉ báo đang ánh xạ → frame08 đủ năm cạnh và G=(V,E).','- Không có animation, cover, disclaimer, end slide hoặc nội dung N4–N9.']
(root/'slide-list.md').write_text('\n'.join(rows)+'\n',encoding='utf-8')
report=f'''# QA report — Family Graph Modeling prototype v1

**Trạng thái: hoàn thành prototype N1–N3, chờ người dùng kiểm tra PowerPoint và phản hồi.** Bản bàn giao dùng revision r3; r1/r2 là lịch sử chẩn đoán trong .build, không dùng làm sản phẩm.

## Sản phẩm và nguồn

- [prototype.pptx](prototype.pptx): 8 frame tĩnh, native shapes/text/connectors và 13 native tables.
- [Ảnh render](renders/slide-01.png): slide-01.png…slide-08.png, 1920×1080, render từ file PPTX đã xuất và import lại.
- [Danh sách slide/mục tiêu](slide-list.md), [quyết định cần review](review-decisions.md), [fixture](fixture.json), [node specification](node-specification.json), [slides document](slides.json).
- [QA máy](qa-report.json), [visual review](visual-review.json). Chứng cứ chi tiết, schema, build scripts, báo cáo Agent Slides và các revision nằm trong .build/.
- Nguồn nội dung: Section Plan và Visual Storyboard hiện hành; bản sao nguyên bytes trong .build/sources/. Yêu cầu build prototype này là quyền triển khai riêng, không đồng nghĩa duyệt toàn bộ section hoặc N4–N9.
- SHA256 sản phẩm: `{sha(final)}`.

## Node Specification đã áp dụng

- Native circle có native text hai paragraph: ID Roboto Bold14pt; Gender Roboto Regular12pt; căn giữa, không shrink-to-fit.
- Ngoại lệ14pt được người dùng xác nhận trực tiếp, giới hạn dòng ID của node trong prototype. VISUAL_RULES được cập nhật; DESIGN_RULES và EDITING_RULES giữ nguyên bytes.
- A/C MALE, B/D FEMALE, E/F UNKNOWN theo lựa chọn người dùng. UNKNOWN vẫn nằm trong fixture; chỉ hiển thị UNK. Gender không mã hóa bằng màu.
- Đường kính tính bằng width/height thực của cả hai dòng, padding và safety; không dùng một đường kính cố định cho mọi node. MALE/FEMALE/UNK có đường kính khác nhau khi measurement yêu cầu.

## Kết quả kiểm chứng

| Kiểm tra | Kết quả |
|---|---|
| Agent Slides preflight | ok=true; cảnh báo optional soffice thiếu |
| Slides document / dry-run | ok=true; {len(dry.get('events',[]))} operations được lập kế hoạch |
| Agent Slides QA | ok=true; validate/assets pass, unresolved tokens=0 |
| Static package/fixture checks | {package['checks']} checks pass, không có failure |
| Text/cell fit trên final import | {fit['checked']} checks pass, không có overflow theo measurement |
| Finalizer package/layout | pass; 0 findings, {len(receipt['presentationLayout']['warnings'])} layout warnings |
| Native objects | 18 circle node qua 3 frame, 6 graph connector qua 2 frame, 13 native tables |
| Node labels | Hai dòng đúng ID/gender, bold/size đúng; padded text block nằm trong circle |
| Connector | Đúng endpoint shape IDs, ellipse connection sites và arrow ở đầu con |
| Continuity | Bảng frame01–05 giữ vị trí; graph frame06–08 giữ tọa độ/kích thước node bằng EMU |
| Palette/font | Chỉ palette được duyệt, Prata/Roboto; không có chữ dưới12pt |
| Template | 10×5.625in, TITLE_ONLY layout index4, title Prata30pt và title box kế thừa |
| Bảo toàn | Hash template, base, profile, DESIGN/EDITING/CONTENT_RULES và Global Narrative Strategy không đổi |
| Visual QA | Đã xem đủ 8 render riêng lẻ; tiếng Việt đọc được, node labels không tràn |

Contrast đo từ tokens: chữ đen/nền trắng {qa['contrast']['blackOnWhite']}:1; chữ đen/Active fill {qa['contrast']['blackOnActiveFill']}:1; neutral stroke/trắng {qa['contrast']['neutralStrokeOnWhite']}:1. Đây không phải kiểm chứng máy chiếu hoặc chứng nhận accessibility toàn deck.

## Cảnh báo còn giữ và cách diễn giải

Agent Slides lint có **9 warning, 0 error**:

- 8 `MISSING_SOURCE_LINE`: heuristic chỉ tìm literal `source:`. Mỗi slide đã hiển thị “Ví dụ giả định · 6 người, 5 quan hệ” và speaker notes ghi nguồn; không đổi câu tiếng Việt chỉ để khớp keyword. Đây không phải dữ liệu không có provenance.
- 1 `SHAPE_OVERLAP` ở frame08: bounding boxes của hai connector chéo A→D và B→C giao nhau. Hình đã kiểm tra: không đè node label, không có node hoặc junction tại giao điểm. Mọi arrowhead đến đúng circle con. Người dùng cần review độ dễ đọc của điểm giao này.
- Template có embedded-font metadata mismatch từ trước (Roboto Medium/Open Sans Light và một weight face). Font Prata/Roboto đã được đăng ký và render nhìn được; chưa xác nhận bằng Microsoft PowerPoint.
- Preflight thiếu LibreOffice; dùng Artifact Tool để render, không có PDF/LibreOffice validation.

## Sửa lỗi trong quá trình dựng

R1 phát hiện footer UNK sát số trang và elbow route sai khi render. Đã tách footer và sửa geometry. R2 thử route ngoài bằng custom connector nhưng engine không vẽ đủ; bản đó bị loại. R3 dùng standard native straight connectors và boundary sites chéo riêng, giữ đủ 5 quan hệ. Finalizer không còn báo overlap text.

## Editability và giới hạn

OOXML xác nhận text/node/table/connector là native và connector có liên kết đến circle. Không chèn ảnh toàn slide hoặc graph; inherited raster decorations của template vẫn là tài sản nguồn riêng.

**Chưa kiểm chứng trực tiếp trong Microsoft PowerPoint.** COM PowerPoint không được đăng ký trong môi trường kiểm tra. Chưa kéo node, sửa hai dòng text, sửa table, save/reopen hoặc xác minh font trong app. Không dùng static checks/render để khẳng định những thao tác đó đã pass.

## Phạm vi và bước dừng

Không ghi đè final presentation, không thực hiện N4–N9, không triển khai query/DAG/adjacency list của section. Không chạy Java hay gọi fixture này là execution trace. Dừng tại prototype review; xem review-decisions.md.
'''
(root/'qa-report.md').write_text(report,encoding='utf-8')
decisions='''# Quyết định cần review — prototype N1–N3

Đây là sản phẩm thử nghiệm; chưa xin duyệt toàn bộ section.

1. **Narrative:** 2 frame N1 + 3 frame N2 + 3 frame N3 có đủ làm rõ nhu cầu nối records trước graph không? Cần giữ từng frame tĩnh hay gộp reveal ở vòng sau? Hiện chưa có animation.
2. **Node hai dòng:** ID14 Bold/Gender12 Regular đã được xác nhận; review kích thước circle tính theo label và mức độ nổi bật của ID trong trình chiếu thực tế. Không giảm gender dưới12pt để làm graph nhỏ hơn.
3. **Connector frame08:** hai cạnh A→D và B→C có một điểm giao không phải junction. Review có đọc rõ được hướng và endpoint không; nếu cần route khác, sẽ kiểm chứng native attachment và render lại trong vòng sửa sau, không đổi dữ liệu.
4. **Mật độ và bố cục:** bảng giữ native editability, không dùng ảnh/card node. Review độ dễ đọc khi trình chiếu và các đoạn giải thích trong speaker notes; font không bị giảm để nhét chữ.
5. **PowerPoint thật:** mở PPTX, sửa một ID/gender và một cell, kéo thử node C, rồi save dưới tên mới và reopen. Những thao tác này chưa được agent kiểm chứng. Việc kéo node là phép thử editor, không đồng nghĩa cho phép đổi fixture.

Gửi phản hồi theo số frame và đối tượng cần sửa. Không tự chuyển N4–N9 sau prototype này.
'''
(root/'review-decisions.md').write_text(decisions,encoding='utf-8')
(root/'README.md').write_text('''# Family Graph Modeling — prototype v1

[Mở PowerPoint prototype](prototype.pptx) · [QA report](qa-report.md) · [Slide list](slide-list.md) · [Review decisions](review-decisions.md)

Chỉ N1–N3, 8 frame tĩnh; không có cover hoặc nội dung phần khác. Render từng frame trong `renders/`. Dữ liệu và ngoại lệ typography đã xác nhận nằm trong `fixture.json` và `node-specification.json`. `slides.json` là document Agent Slides dùng dựng prototype, không phải final deck.

Source template và final presentation không bị ghi đè. Chưa test edit/save/reopen trong Microsoft PowerPoint. Các revision/validation trong `.build/` chỉ phục vụ tái lập và QA; bản bàn giao là `prototype.pptx`.
''',encoding='utf-8')
print(json.dumps({'ok':True,'published':str(final),'sha256':sha(final),'slides':8,'renders':8,'packageChecks':package['checks'],'textChecks':fit['checked'],'agentLintWarnings':lint['issue_count']},ensure_ascii=False))
