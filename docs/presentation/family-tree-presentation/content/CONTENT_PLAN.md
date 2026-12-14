# CONTENT_PLAN — Trạng thái workflow và nội dung

**Gate typography hiện tại: LaTeX → SVG-first; pilot giới hạn ở slide 15.** Yêu cầu ngày 22/10/2026 thay OMML-first; quy tắc hiện hành ở [Technical Typography Rules](../rules/TECHNICAL_TYPOGRAPHY_RULES.md), và kết quả thử ở [SVG pilot QA](../output/sections/family-graph-modeling-v3/math-svg-slide15-pilot/qa-report.md). Kiểm tra trong Microsoft PowerPoint chưa được thực hiện; [Native Math Proof](sections/family-graph-modeling/NATIVE_MATH_PROOF.md) chỉ còn là quyết định lịch sử.

V2 vẫn là bản bàn giao trước, chưa được sửa typography hoàn chỉnh. V3 chỉ là thử nghiệm chưa đạt; không gọi là release hoặc QA PASS. Không tự thay renderer bằng SVG/fallback. Không triển khai section tiếp theo.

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
| Sản phẩm hiện hành | [v2](../output/sections/family-graph-modeling-v2/README.md):15 slide/15 renders, native evidence, QA; V1 giữ nguyên |
| Gate tiếp theo | G6 user review; chưa triển khai section khác hoặc deck toàn bài |

Mở đầu: Motivation → Problem Statement → Input/Output → Modeling. Giữ fixture sáu người/năm cạnh, Node Specification hai dòng ID14/Gender12. Không có slide riêng chỉ do đổi highlight; CONTENT/HYBRID phải hiển thị lập luận cốt lõi. Ví dụ là minh họa contract, không runtime Java.

## Lịch sử triển khai được giữ nguyên


- Global Outline cũ đã bị thay thế bởi Global Narrative Strategy và chỉ lưu trong [history](history/GLOBAL_OUTLINE.superseded.md); không là gate hiện hành.
- Prototype Family Graph Modeling N1–N3 được dựng theo yêu cầu riêng và xác nhận node ID Roboto Bold14pt/Gender Roboto Regular12pt cùng gender fixture. [Prototype và hồ sơ](../output/prototypes/family-graph-v1/README.md) giữ nguyên.
- Sau đó người dùng đã cho phép dựng toàn section N1–N9; v1 gồm 24 slide vật lý với các trạng thái reveal tĩnh. [Bản dựng và QA lịch sử](../output/sections/family-graph-modeling-v1/README.md), [danh sách slide lịch sử](../output/sections/family-graph-modeling-v1/slide-list.md) và snapshot Plan/Storyboard trong .build/sources/ được giữ nguyên.
- Người dùng phản hồi v1 thiếu content slides giải thích kiến thức và yêu cầu sửa workflow. Kết quả QA kỹ thuật cũ không được hiểu là section đã được chấp thuận về Content Coverage hoặc architecture.
- Lượt refactor trước chỉ sửa tài liệu và dừng tại Workflow/Ruleset Review Gate. Việc build v2 được cấp quyền trong yêu cầu mới, không suy từ lịch sử.


## Giới hạn và điểm dừng

Chưa kiểm chứng edit/save/reopen trong Microsoft PowerPoint vì ứng dụng không có trên máy. Font metadata warning và lint heuristic được công bố trong [QA](../output/sections/family-graph-modeling-v2/qa-report.md). Không sửa source/contract ứng dụng, template hoặc output toàn bài. Các phiên bản trước và nguồn Plan/Storyboard ngoài project được giữ nguyên.
