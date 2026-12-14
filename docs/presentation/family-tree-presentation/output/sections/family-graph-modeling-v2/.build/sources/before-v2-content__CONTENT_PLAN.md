# CONTENT_PLAN — Trạng thái workflow và nội dung

**Gate hiện tại: Workflow/Ruleset Review Gate.** Lượt hiện tại chỉ refactor quy trình/ruleset theo yêu cầu người dùng. Không triển khai nội dung section, architecture, Specs hoặc PPTX.

## Hợp đồng và quy trình hiện hành

[GLOBAL_NARRATIVE_STRATEGY.md](GLOBAL_NARRATIVE_STRATEGY.md) giữ năm nhóm phương pháp đã duyệt: Narrative Flow, Reasoning Strategy, Explanation Strategy, Visual Communication, Information Density & Continuity. Đây không phải năm section của bài.

[CONTENT_RULES](../rules/CONTENT_RULES.md) giữ nguyên văn C01–C08, bổ sung C09 theo yêu cầu refactor. Bản cập nhật strategy cụ thể hóa nội dung cốt lõi phải hiển thị, ba vai trò slide và sự phân biệt narrative step / visual state / physical slide; không quyết định nội dung hoặc số slide section.

**Global Narrative Strategy → Section Content Plan → Visual Storyboard → Content–Visual Architecture → Slide Specs → Build → Render → QA**

[WORKFLOW.md](../WORKFLOW.md) là nguồn chi tiết duy nhất về trách nhiệm, đầu vào/đầu ra, gates và coverage; [AGENTS.md](../AGENTS.md) quy định cách thực thi. File này chỉ theo dõi trạng thái.

## Trạng thái và quyền thực hiện

| Hạng mục | Trạng thái / căn cứ |
|---|---|
| C01–C08 | Đã duyệt trước đây; giữ nguyên văn |
| C09 và workflow refactor | Được yêu cầu bổ sung/triển khai qua “WORKFLOW & RULESET REFACTOR ONLY” và “PLEASE IMPLEMENT THIS PLAN”; bộ tài liệu cập nhật dừng để review |
| Global Narrative Strategy nền tảng | Đã duyệt qua yêu cầu triển khai toàn văn và các bổ sung Slide–Speech Separation, Adaptive Narrative Structure, Logical Transition |
| Điều chỉnh strategy lần này | Chỉ cụ thể hóa C09 và đồng bộ workflow; không thay năm nhóm hoặc tự phê duyệt nội dung section |
| Quyền thực hiện lượt hiện tại | Chỉ sáu tài liệu workflow/ruleset; không bao phủ lập architecture/Specs, sửa nội dung hoặc thao tác PPTX |
| Section Plan/Storyboard hiện có | Nguồn và snapshot giữ nguyên; không ghi nhận thêm approval toàn bộ chỉ vì từng có lệnh build |
| Architecture/Specs section | Không tạo hoặc sửa trong lượt này; authoring operations cũ không được tự coi là architecture/Specs đã duyệt theo workflow mới |
| Gate tiếp theo | Người dùng review workflow/ruleset; chưa tự chuyển sang một bước nội dung hoặc build |

Phê duyệt tài liệu và quyền triển khai xuyên suốt phải ghi riêng theo WORKFLOW. Một lệnh build không tự duyệt các đầu vào chưa duyệt. Việc thực thi phương án refactor không phê duyệt các tài liệu section.

## Lịch sử triển khai được giữ nguyên

- Global Outline cũ đã bị thay thế bởi Global Narrative Strategy và chỉ lưu trong [history](history/GLOBAL_OUTLINE.superseded.md); không là gate hiện hành.
- Prototype Family Graph Modeling N1–N3 được dựng theo yêu cầu riêng và xác nhận node ID Roboto Bold14pt/Gender Roboto Regular12pt cùng gender fixture. [Prototype và hồ sơ](../output/prototypes/family-graph-v1/README.md) giữ nguyên.
- Sau đó người dùng đã cho phép dựng toàn section N1–N9; v1 gồm 24 slide vật lý với các trạng thái reveal tĩnh. [Bản dựng và QA lịch sử](../output/sections/family-graph-modeling-v1/README.md), [danh sách slide lịch sử](../output/sections/family-graph-modeling-v1/slide-list.md) và snapshot Plan/Storyboard trong .build/sources/ được giữ nguyên.
- Người dùng phản hồi v1 thiếu content slides giải thích kiến thức và yêu cầu sửa workflow. Kết quả QA kỹ thuật cũ không được hiểu là section đã được chấp thuận về Content Coverage hoặc architecture.
- Chưa có deck toàn bài. Chưa kiểm chứng edit/save/reopen trong Microsoft PowerPoint. Không tạo v2, architecture hoặc Specs trong lượt refactor này.

## Khi nhận nhiệm vụ tiếp theo

Đối chiếu phiên bản/phê duyệt của từng đầu vào và ủy quyền theo WORKFLOW, thay vì suy quyền từ lịch sử. Architecture phải được phép triển khai trước Specs; coverage trước build phải PASS. Thay đổi đầu vào làm các đầu ra phụ thuộc cần rà soát lại. Không tự điền trạng thái approved hoặc PASS cho tài liệu/kiểm tra chưa được xác nhận.

Xem [ghi chú provenance lịch sử](history/README.md). Việc cập nhật file theo dõi này không sửa nội dung section, PLAN/Storyboard nguồn hoặc chỉ mục Slide Specs.
