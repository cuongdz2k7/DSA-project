# EDITING_RULES — v1.0

Ngày22/10/2026. Hướng Phase 2 đã được người dùng phê duyệt; bộ proof dừng tại **Design System review gate**. Không có quyền tự thực hiện Phase 3 hoặc full deck.

## Native objects và naming

| ID | Quy tắc |
|---|---|
| E-N01 | Text, circle node và connector là native PowerPoint objects; table là native table, chart ưu tiên native chart có dữ liệu chỉnh sửa được |
| E-N02 | Không rasterize toàn graph/table/trace hoặc toàn slide. PNG chỉ là preview/QA artifact; không chèn lại làm giả native content |
| E-N03 | Shape names nhất quán: `sNN_title`, `sNN_body_<key>`, `graph_<graphID>_node_<nodeID>_state_<state>`, `graph_<graphID>_edge_<sourceID>_to_<targetID>`, `table_<key>`, `chart_<key>`. Node/edge ID logic phải giữ ổn định qua frame; slide có thể có tên lặp theo cùng graph |
| E-N04 | Connector giữ reference endpoint shape IDs và connection sites khi API hỗ trợ; không chỉ vẽ đoạn line trông như đã nối |
| E-N05 | Tên dài được rút thành ID chỉ ở display label. Giữ mapping trong fixture/key/notes; không thay đổi dữ liệu nguồn |

## Bảo toàn và quyền chỉnh sửa

**E-P01:** Không sửa `templates/template.pptx`. Proof dùng bản import từ base, lưu trong `contracts/phase2-proof/`; không ghi đè source/base hoặc artifacts Phase 1 để che thay đổi.

**E-P02:** Không tự thay đổi dữ liệu hoặc logic thuật toán để làm đẹp. Mỗi proof ghi rõ nguồn synthetic fixture; khi làm với nội dung thực sau này phải dùng nguồn đã kiểm chứng.

**E-P03:** Không tự giảm font, thêm màu, đổi hình node hoặc bật shadow/gradient để chữa lỗi. Sửa bounding box, routing, khoảng cách, display ID hoặc số frame phù hợp. Nếu cần thay hướng đã duyệt, ghi rõ vấn đề, phương án, lý do và xin phê duyệt trước khi áp dụng.

**E-P04:** Ngoại lệ Roboto14pt cho graph/trace phải có record gồm role, phạm vi slide/object, lý do và phê duyệt người dùng. Danh sách ngoại lệ hiện trống. Không xem Consolas14pt pseudocode là ngoại lệ graph.

**E-P05:** Chỉ cập nhật ba rules files này và cấu hình kỹ thuật cần thiết cho Phase 2. `CONTENT_RULES.md`, `content/`, `deck/`, output toàn bài và kế hoạch Phase 3 giữ nguyên.

## Sau mỗi lần chỉnh sửa

**E-V01:** Kiểm tra profile đúng schema Agent Slides; không đưa role mapping, palette object hay exception record vào field ngoài schema. Dùng policy/checker riêng và công bố coverage.

**E-V02:** Đối chiếu fixture với exported PPTX: node/edge IDs, state colors, font role, circle containment, tọa độ qua frame, native table/chart và data cache/workbook. Render lại file đã export, không chỉ xem model trước export.

**E-V03:** So sánh template: canvas, title position, font pairing, background và whitespace. Phải phân biệt inherited decorative raster với graph/data native mới.

**E-V04:** Lưu validation có scope, lỗi, cảnh báo và các kiểm tra chưa thực hiện. Không gọi parser/render success là đã kiểm thử Microsoft PowerPoint. Nếu app không có, ghi rõ việc chưa kéo/sửa/save/reopen trong app.

**E-V05:** Dừng tại Design System review gate sau bàn giao. Các thông số sizing của proof là lựa chọn thực thi có evidence; không biến thành quy tắc kích thước cố định áp mọi graph. Không tự hoàn thiện phase tiếp theo.

Xem [rule-coverage.md](../contracts/phase2-proof/rule-coverage.md) và [phase2-report.md](../contracts/phase2-proof/phase2-report.md) cho khả năng kiểm tra thực tế và giới hạn.

## Equation/code editability — cập nhật hiện hành

Áp dụng [Technical Typography Rules](TECHNICAL_TYPOGRAPHY_RULES.md): MATH dùng LaTeX source và SVG vector primary trong PPTX; giữ source/metadata để tái tạo. SVG không chỉnh trực tiếp bằng Equation Editor. CODE là native text/rich runs Consolas, giữ indentation. Kiểm tra manifest; phân biệt cấu trúc SVG/OOXML, kết quả render engine và thao tác thực tế trong PowerPoint. Giới hạn phạm vi Phase 2 ở trên là lịch sử.
