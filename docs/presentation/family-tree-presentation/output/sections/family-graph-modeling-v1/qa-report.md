# QA — Family Graph Modeling v1

**Đã hoàn thành Build → Render → QA → Fix cho toàn section N1–N9.** Có 24 slide vật lý, gồm các trạng thái reveal tĩnh, không phải 24 chủ đề hoặc 9 step = 9 slide. Chỉ section này được dựng; prototype N1–N3 và template gốc được giữ nguyên.

## Bản bàn giao

- [presentation.pptx](presentation.pptx) — bản đã finalization và kiểm tra đúng hash.
- [preview.png](preview.png) — contact sheet; [renders/](renders/) có 24 PNG 1920×1080 và layout JSON từ final PPTX.
- [slide-list.md](slide-list.md) — tiêu đề, nhiệm vụ nhận thức và lý do phân chia các slide.
- [qa-report.json](qa-report.json) — tổng hợp có thể đọc bằng máy; [qa/](qa/) giữ kết quả công cụ nguyên vẹn.
- [slides.json](slides.json), [fixture.json](fixture.json), [node-specification.json](node-specification.json) — slide operations và dữ liệu tác giả.

## Kết quả kỹ thuật

| Hạng mục | Kết quả và phạm vi |
|---|---|
| Agent Slides preflight | PASS; 1 warning optional `soffice` không có. PNG thực tế dùng ArtifactTool. |
| Agent Slides dry-run | PASS; 637 operations hợp lệ. |
| Agent Slides QA | `ok: true`; validate/assets 0 issue, 0 unresolved token. |
| Agent Slides lint | 14 warning records `SHAPE_OVERLAP`, tương ứng 15 cặp bounding box; không tắt lint hoặc đổi profile. |
| Finalizer package/layout | 0 package finding, 0 layout finding, 0 layout warning. |
| Package/fixture checks | 2.660 kiểm tra PASS: shape/table native, typography, palette, cạnh, query minh họa, hai chỉ mục, reset và stable geometry. Đây là static/OOXML và kiểm tra toán học fixture. |
| Text-fit | 616 kiểm tra bằng actual Prata/Roboto font metrics trên final exported/reimported PPTX; 0 fail. |
| Graph | 96 circle nodes, 72 native attached graph connectors trên 16 trạng thái; đủ ID14 bold + Gender12 regular, label 2 dòng căn giữa, node size tính theo chữ và padding. |
| Tables | 22 native PowerPoint tables; dữ liệu từng hàng đối chiếu fixture, chỉ mục hoàn chỉnh suy ra độc lập từ 5 cạnh. Không có numeric amount table cần kiểm tra tổng tiền. |
| Rasterization | 0 picture do slide sở hữu; graph, text và table không rasterize. Các decorative pictures kế thừa từ template vẫn giữ nguyên. |
| Protected inputs | Hash template, base, profile, DESIGN/EDITING/CONTENT/GLOBAL_NARRATIVE_STRATEGY và prototype giữ nguyên. VISUAL_RULES chỉ bổ sung phạm vi áp dụng node 2 dòng theo yêu cầu, được khóa hash trước build. |

### Các warning overlap đã đối chiếu

`SHAPE_OVERLAP` dùng bounding box chữ nhật. Trên các slide có graph đầy đủ, A→D giao B→C một lần; giao cắt không có node/junction. Slide13 còn có bounding box cạnh phản ví dụ E→A giao bounding box chính node nguồn E. Connector gắn cổng trái, không xuyên label. Kiểm tra khoảng cách đoạn thẳng đến mọi node không phải endpoint đều đạt. Đã xem đủ ảnh render 01–24; không thấy đường nối che node hoặc chữ. Chi tiết: [qa/lint-disposition.json](qa/lint-disposition.json). Đây là warning được giữ lại với giải thích, không phải zero-warning deck.

## Kiểm tra nội dung và visual

- Luồng đi từ những gì records đã lưu, qua nhu cầu nối quan hệ nhiều thế hệ, rồi mới ánh xạ sang graph. Không nói records không truy xuất được hoặc graph luôn tối ưu.
- Bộ fixture chính giữ A–F và đúng A→C, B→C, A→D, B→D, C→E. F luôn có mặt trong mô hình đầy đủ, không bịa quan hệ cho F.
- A/C MALE; B/D FEMALE; E/F UNKNOWN. `UNK` chỉ là display label. Màu biểu diễn active/result/error, không biểu diễn gender.
- Node giữ cùng tọa độ EMU trên toàn bộ 16 frame có graph. Hai đường chéo dùng cổng nối khác cạnh dọc, tránh đè arrowhead. E được đặt lệch trái nhất quán để cạnh giả định E→A không xuyên C.
- Trạng thái query có nhãn về input/phạm vi/output; graph và lời giải thích đồng bộ. Ba đời tính cả source là tối đa hai cạnh đi lên. Gia phả E gồm E,C,A,B; tổ tiên chung E/D trong phạm vi minh họa là A/B. Các đường bằng chứng đã kiểm tra từ chính fixture.
- E→A chỉ có ở slide13 và được ghi rõ phản ví dụ giả định; slide14 bỏ cạnh đó, trả graph gốc và reset màu. DAG là điều kiện cần, không thay mọi quy tắc validation của project.
- Phân biệt vòng khi bỏ hướng với chu trình có hướng; giữ đúng arrowhead, không sao chép C để ép thành tree.
- Các bước children/parents còn dở ghi `Chưa dựng`; chỉ bảng hoàn chỉnh mới dùng ∅. Hai chỉ mục tham chiếu cùng năm quan hệ, không tạo mười quan hệ mới.
- Bảng ID là biểu diễn khái niệm. Source `FamilyGraph` lưu persons/edges; `FamilyTreeBuilder` dựng hai map chứa `ParentChildEdge`. Không gán nhầm adjacency-list ID table cho implementation.
- Đếm bộ nhớ với n=|V|, m=|E|, giả định ID/tham chiếu kích thước hằng số: hàng O(n) + mục kề O(m); thêm chỉ mục ngược tăng hằng số. Không gọi đây là benchmark Java.
- Giữ Prata/Roboto, palette đã duyệt, native objects và template TITLE_ONLY. Không shrink font để ép nội dung. Tiếng Việt và label đã xem trên tất cả PNG; phần giải thích dài nằm trong speaker notes.

## Các sửa đổi và vòng kiểm tra

Bản authoring được chuyển thành Agent Slides operations, dry-run, render thành PPTX, chạy first-party finalizer, import lại đúng file cuối để render 24 PNG rồi chạy QA. Rà soát đã điều chỉnh tuyến cạnh/điểm neo và vị trí E trên toàn graph; bố cục N8 giữ hai cách tra cứu gọn mà không đổi hướng cạnh hoặc giảm font. Kết quả cuối được render lại và kiểm tra sau sửa. Lint bounding-box vẫn giữ nguyên để reviewer thấy giới hạn của heuristic.

## Giới hạn chưa kiểm chứng

1. **Chưa render, kéo sửa node/text/connector, save và reopen trong Microsoft PowerPoint.** COM ProgID PowerPoint không khả dụng trong môi trường này. Native OOXML và finalizer PASS chứng minh cấu trúc, không chứng minh hành vi editor Microsoft PowerPoint.
2. Font decoder báo một số mismatch metadata family/subfamily từ font nhúng kế thừa (Roboto Medium/Roboto, italic/weight và Open Sans Light/Open Sans). Actual Prata/Roboto đã nạp để đo và render; chưa xác nhận cách PowerPoint trên máy người dùng chọn font/glyph.
3. Không có soffice, nên chưa cross-render LibreOffice/PDF. Tất cả preview ở đây là ArtifactTool render, không phải screenshot Microsoft PowerPoint.
4. Model contract/source Java đã đọc tĩnh; **không chạy query Java hoặc kiểm thử runtime trong lượt dựng slide**. Kết quả minh họa được kiểm tra độc lập trên fixture giả định.
5. Tính rõ ràng narrative là author review, chưa đo bằng audience study; nhịp click của 24 trạng thái nên được người thuyết trình kiểm tra khi rehearsal. Chưa thiết lập animation policy toàn bài.

## Nguồn và provenance

Section Plan và Visual Storyboard hiện hành được snapshot nguyên bytes trong `.build/sources/`; danh mục đường dẫn/hash ở [qa/source-provenance.json](qa/source-provenance.json). C01–C08 và Global Narrative Strategy không bị viết lại.

Đối chiếu implementation: `docs/contracts/model-contract.md` (Person, parent→child, phạm vi ba đời, bằng chứng tổ tiên); `FamilyGraph.java:4–10` (persons/edges); `FamilyTreeBuilder.java:35–47` (hai map chứa edge). Các tham chiếu trong notes chỉ rõ kết quả giả định, không phải Java execution.

Định nghĩa directed graph/DAG và adjacency-list được đối chiếu [Princeton — Directed Graphs](https://algs4.cs.princeton.edu/42digraph/). Tài liệu [Digraph API](https://algs4.cs.princeton.edu/code/javadoc/edu/princeton/cs/algs4/Digraph.html) xác nhận chi phí biểu diễn adjacency list theo số đỉnh và cạnh; phân tích hai chỉ mục là phép đếm của section này. Không đưa nội dung thuật toán chi tiết từ nguồn đó vào section.

**Gate bàn giao:** review bản dựng đầy đủ Family Graph Modeling; chưa triển khai section tiếp theo, không ghi đè final presentation toàn bài.
