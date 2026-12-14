from pathlib import Path
import shutil,re,json
root=Path(__file__).resolve().parent.parent;project=root.parents[2]
for rel in ['AGENTS.md','WORKFLOW.md','README.md','content/CONTENT_PLAN.md','content/SLIDE_SPECS.md','output/README.md']:
 p=project/rel;backup=root/'.build/sources'/('before-v2-'+rel.replace('/','__'))
 if not backup.exists():shutil.copyfile(p,backup)

p=project/'rules/CONTENT_RULES.md';s=p.read_text(encoding='utf-8')
a=s.index('\n\n');b=s.index('\n\n| ID |')
s=s[:a]+'''\n\nC01–C08 đã được người dùng phê duyệt trong Phase 3 và giữ nguyên văn. C09 được bổ sung theo yêu cầu refactor workflow; C10 được người dùng yêu cầu ghi file và áp dụng trong lệnh dựng Family Graph Modeling theo G1–G4 mới nhất đã duyệt. Quyền/phê duyệt của từng section được ghi riêng tại [CONTENT_PLAN](../content/CONTENT_PLAN.md); không suy quyền build từ việc ruleset tồn tại.'''+s[b:]
p.write_text(s,encoding='utf-8')

p=project/'AGENTS.md';s=p.read_text(encoding='utf-8').replace('C01–C09','C01–C10')
s=s.replace('## C09 và kiến trúc slide','## C09/C10 và kiến trúc slide')
s=s.replace('## Thư mục và bảo toàn','C10 áp dụng cho CONTENT và phần lý thuyết của HYBRID: xác định thông điệp, kiến thức, lập luận và kết luận/cầu nối trước layout. Định nghĩa/công thức/ví dụ không thay giải thích hoặc chứng minh tổng quát; chọn phương pháp theo nhiệm vụ. Kiểm tra phần hiển thị trong coverage, không chỉ notes. Đây là cấu trúc logic, không phải bốn ô cố định.\n\n## Thư mục và bảo toàn')
s=s[:s.index('## Trạng thái hiện tại')]+'''## Trạng thái hiện tại

**G6 — Delivery Review cho Family Graph Modeling v2.** Người dùng đã phê duyệt rõ G1–G4 mới nhất và ủy quyền tạo Specs rồi Build → Render → QA không dừng trung gian. [Approval record](content/sections/family-graph-modeling/APPROVAL.md) ghi nguyên căn cứ. Specs được agent chuẩn hóa theo ủy quyền, không tự gọi là người dùng đã review từng Specs.

C09/C10 đã áp dụng; coverage trước và sau build PASS, artifact và giới hạn kiểm chứng tại [v2](output/sections/family-graph-modeling-v2/README.md). Dừng sau bàn giao để review; không triển khai section khác. Không có quyền sửa Java source hoặc contract ứng dụng.

V1 và prototype giữ nguyên. Gate docs-only của lượt refactor trước là lịch sử; nhiệm vụ build hiện tại được cấp quyền mới rõ ràng, không kế thừa từ lệnh build cũ. Trạng thái/lịch sử chi tiết ở CONTENT_PLAN.
'''
p.write_text(s,encoding='utf-8')

p=project/'WORKFLOW.md';s=p.read_text(encoding='utf-8')
s=s.replace('**Phiên bản: 1.0.** Được triển khai theo phương án Workflow & Ruleset Refactor do người dùng yêu cầu. **Gate của lượt refactor: Workflow/Ruleset Review Gate.** Tài liệu này mô tả quy trình chung, không tạo kế hoạch, architecture, Specs hoặc slide cho một section cụ thể.','**Phiên bản: 1.1.** Quy trình chung được người dùng yêu cầu refactor; bổ sung cách thực thi C10 theo lệnh dựng section mới nhất. Trạng thái/gate của nhiệm vụ hiện tại nằm trong CONTENT_PLAN; tài liệu này không tự cấp quyền tạo nội dung hoặc PPTX.')
s=s.replace('gồm C09;','gồm C09/C10;').replace('triển khai, C09.','triển khai, C09/C10.')
s=s.replace('- Thông điệp chính và kiến thức bắt buộc hiển thị.','- Thông điệp chính và kiến thức bắt buộc hiển thị.\n- Với CONTENT/phần lý thuyết HYBRID, ghi kiến thức, cách lập luận và kết luận/cầu nối theo C10 trước layout; chọn phương pháp phù hợp với định nghĩa, cơ chế, so sánh, chứng minh hoặc độ phức tạp. Không biến chúng thành bốn khối cố định.')
s=s.replace('Đây là quy định cho công việc tương lai; lượt refactor này không tạo manifest, schema, placeholder hay ví dụ architecture của section.','Việc tạo/sửa architecture phải có phạm vi và quyền triển khai riêng theo các gate; không suy quyền từ quy định workflow.')
s=s.replace('## Gate của lượt refactor\n','## Phạm vi lịch sử của lượt refactor docs-only\n\nĐoạn này ghi lại giới hạn của nhiệm vụ refactor trước đây, không là lệnh cấm cho mọi nhiệm vụ tương lai. Yêu cầu trực tiếp mới nhất và trạng thái tại CONTENT_PLAN quyết định quyền hiện hành.\n\n')
p.write_text(s,encoding='utf-8')

p=project/'content/CONTENT_PLAN.md';old=p.read_text(encoding='utf-8')
history=old.split('## Lịch sử triển khai được giữ nguyên')[1].split('## Khi nhận nhiệm vụ tiếp theo')[0]
history=history.replace('- Chưa có deck toàn bài. Chưa kiểm chứng edit/save/reopen trong Microsoft PowerPoint. Không tạo v2, architecture hoặc Specs trong lượt refactor này.','- Lượt refactor trước chỉ sửa tài liệu và dừng tại Workflow/Ruleset Review Gate. Việc build v2 được cấp quyền trong yêu cầu mới, không suy từ lịch sử.')
p.write_text('''# CONTENT_PLAN — Trạng thái workflow và nội dung

**Gate hiện tại: G6 — Delivery Review, Family Graph Modeling v2.** Bản dựng đã hoàn thành Build → Render → QA → Fix; dừng để người dùng review, không mở section tiếp theo.

## Hợp đồng và workflow

[Global Narrative Strategy](GLOBAL_NARRATIVE_STRATEGY.md) giữ năm nhóm phương pháp, không là section outline. [CONTENT_RULES](../rules/CONTENT_RULES.md) gồm C01–C10; C01–C08 giữ nguyên. C09 phân bổ content/visual; C10 thiết kế lập luận lý thuyết trước layout.

**Global Narrative Strategy → Section Content Plan → Visual Storyboard → Content–Visual Architecture → Slide Specs → Build → Render → QA**

[WORKFLOW](../WORKFLOW.md) là nguồn quy trình/gate; [AGENTS](../AGENTS.md) quy định thực thi. File này theo dõi phạm vi/phê duyệt, không cấp quyền ngầm.

## Phê duyệt và quyền hiện hành

| Hạng mục | Trạng thái / căn cứ |
|---|---|
| G1–G4 Family Graph Modeling | Người dùng phê duyệt rõ kế hoạch mới nhất trong cuộc trò chuyện; [record](sections/family-graph-modeling/APPROVAL.md) |
| G5 Specs → Build → Render → QA | Được ủy quyền triển khai ngay, không xin duyệt trung gian; không gọi Specs là đã được người dùng review riêng |
| C09/C10 | Người dùng yêu cầu áp dụng và cập nhật file nếu thiếu; C09 đã có, C10 bổ sung |
| Mục tiêu query2 | Kiểm tra hôn nhân cận huyết theo tiêu chí tổ tiên chung trong ba đời của project; không là kết luận pháp lý/y khoa tổng quát |
| Section Content Plan | [PLAN](sections/family-graph-modeling/PLAN.md), chỉ phạm vi được giao |
| Visual Storyboard | [Storyboard](sections/family-graph-modeling/VISUAL_STORYBOARD.md), theo narrative step, không là danh sách slide |
| G4 Content–Visual Architecture | [Manifest](sections/family-graph-modeling/SLIDE_ARCHITECTURE.md), source quyết định kiến thức và nhiệm vụ slide |
| G5 Specs | [Specs](sections/family-graph-modeling/SLIDE_SPECS.md) + JSON, agent chuẩn hóa theo ủy quyền |
| Coverage trước build | PASS; [record](sections/family-graph-modeling/CONTENT_COVERAGE.prebuild.json) |
| Coverage sau build | PASS trên PPTX; [record](sections/family-graph-modeling/CONTENT_COVERAGE.postbuild.json) |
| Sản phẩm hiện hành | [v2](../output/sections/family-graph-modeling-v2/README.md):15 slide/15rենders, native evidence, QA; V1 giữ nguyên |
| Gate tiếp theo | G6 user review; chưa triển khai section khác hoặc deck toàn bài |

Mở đầu: Motivation → Problem Statement → Input/Output → Modeling. Giữ fixture sáu người/năm cạnh, Node Specification hai dòng ID14/Gender12. Không có slide riêng chỉ do đổi highlight; CONTENT/HYBRID phải hiển thị lập luận cốt lõi. Ví dụ là minh họa contract, không runtime Java.

## Lịch sử triển khai được giữ nguyên
'''.replace('15rենders','15 renders')+history+'''
## Giới hạn và điểm dừng

Chưa kiểm chứng edit/save/reopen trong Microsoft PowerPoint vì ứng dụng không có trên máy. Font metadata warning và lint heuristic được công bố trong [QA](../output/sections/family-graph-modeling-v2/qa-report.md). Không sửa source/contract ứng dụng, template hoặc output toàn bài. Các phiên bản trước và nguồn Plan/Storyboard ngoài project được giữ nguyên.
''',encoding='utf-8')

(project/'content/SLIDE_SPECS.md').write_text('''# SLIDE_SPECS — Chỉ mục

| Section | Specs | Trạng thái |
|---|---|---|
| Family Graph Modeling v2 | [Markdown](sections/family-graph-modeling/SLIDE_SPECS.md) / [JSON](sections/family-graph-modeling/SLIDE_SPECS.json) | Agent chuẩn hóa từ G4 đã duyệt theo ủy quyền không dừng trung gian; coverage trước/sau build PASS; dừng G6 |

[Architecture](sections/family-graph-modeling/SLIDE_ARCHITECTURE.md), [approval/quyền](sections/family-graph-modeling/APPROVAL.md), [bản dựng](../output/sections/family-graph-modeling-v2/README.md). Không tự coi quyền build là người dùng đã review từng Specs. Chưa triển khai section khác.

V1 gồm24slide và authoring ops là hồ sơ lịch sử, không là Specs được review riêng; giữ nguyên tại [v1](../output/sections/family-graph-modeling-v1/README.md).
''',encoding='utf-8')

p=project/'README.md';s=p.read_text(encoding='utf-8')
start=s.index('**Gate hiện tại:');end=s.index('\n\n**Global Narrative Strategy',start)
s=s[:start]+'''**Gate hiện tại: G6 — Delivery Review, Family Graph Modeling v2.** Người dùng phê duyệt G1–G4 và ủy quyền Specs → Build → Render → QA. Bản mới15slide theo C09/C10, giữ V1 và template. Dừng review, không triển khai section khác.

[PowerPoint v2](output/sections/family-graph-modeling-v2/presentation.pptx) · [Preview](output/sections/family-graph-modeling-v2/preview.png) · [QA](output/sections/family-graph-modeling-v2/qa-report.md) · [Architecture](content/sections/family-graph-modeling/SLIDE_ARCHITECTURE.md) · [Specs](content/sections/family-graph-modeling/SLIDE_SPECS.md)'''+s[end:]
s=s.replace('[C01–C08 giữ nguyên; bổ sung C09]','[C01–C08 giữ nguyên; C09/C10]').replace('[trạng thái và tham chiếu authoring plan section]','[chỉ mục Specs và trạng thái quyền]')
s=s.replace('│   └── history/            [Global Outline cũ, không còn hiệu lực]','│   ├── sections/family-graph-modeling/ [Plan, Storyboard, Architecture, Specs, Coverage]\n│   └── history/            [Global Outline cũ, không còn hiệu lực]')
s=s.replace('│   └── sections/family-graph-modeling-v1/ [PPTX N1–N9, 24 renders, QA, slide operations]','│   ├── sections/family-graph-modeling-v1/ [giữ nguyên lịch sử]\n│   └── sections/family-graph-modeling-v2/ [15slide, PPTX, renders, QA, coverage]')
s=s.replace('C09 quy định Content–Visual Balance, ba vai trò slide và phân biệt narrative step/visual state/physical slide.','C09 quy định Content–Visual Balance, ba vai trò slide và phân biệt narrative step/visual state/physical slide. C10 quy định cấu trúc lập luận lý thuyết trước layout, không ép bốn khối.')
s=s.replace('Không tạo architecture, Specs hoặc artifact slide cho lượt refactor này; không tự triển khai section tiếp theo.','Lượt docs-only đã kết thúc; nhiệm vụ mới cấp quyền dựng v2 riêng. Chưa kiểm chứng sửa/lưu/mở lại trong Microsoft PowerPoint. Không tự triển khai section tiếp theo.')
p.write_text(s,encoding='utf-8')
(project/'output/README.md').write_text('''# Output

Hiện hành: [Family Graph Modeling v2](sections/family-graph-modeling-v2/README.md) —15slide theo G4, gồm content/lập luận và visual, native PPTX,15renders, coverage và QA. **Dừng tại G6 — Delivery Review.** Chưa kiểm chứng Microsoft PowerPoint edit/save/reopen.

Lịch sử giữ nguyên: [v1](sections/family-graph-modeling-v1/README.md)24slide, người dùng đã phản hồi thiếu content; [Prototype N1–N3](prototypes/family-graph-v1/README.md).

`output/presentation.pptx` và QA toàn bài chưa tạo. Các bản section có thư mục riêng, không ghi đè final toàn bài hoặc template.
''',encoding='utf-8')
print(json.dumps({'ok':True,'gate':'G6 Delivery Review','rules':'C09/C10 applied; C01-C08 unchanged','updatedDocs':8}))
