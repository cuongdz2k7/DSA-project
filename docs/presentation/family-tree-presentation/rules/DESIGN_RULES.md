# DESIGN_RULES — v1.0

Ngày: 22/10/2026. **Căn cứ: hướng thiết kế Phase 2 được người dùng phê duyệt trong yêu cầu triển khai.** Trạng thái: đã chuẩn hóa; file kiểm chứng đang ở Design System review gate. Chưa cho phép Phase 3 hoặc dựng toàn bài.

## Phạm vi và thứ tự ưu tiên

Yêu cầu phê duyệt Phase 2 là nguồn quyết định chính. Các giá trị đo từ template trong [Phase 1 handoff](../contracts/phase2-handoff.md) là nguồn tham chiếu. Những đề xuất cũ trái với yêu cầu mới (node chữ nhật, graph14–16pt, chỉ dùng palette gốc) không có hiệu lực.

**Identity: Technical Editorial Minimalism.** Kế thừa Prata/Roboto, canvas trắng 10×5.625in, title geometry và khoảng trắng của template. Semantic palette là phần bổ sung được người dùng cho phép; không thay đổi theme/source PPTX để giả rằng nó thuộc dữ liệu trích xuất.

## Typography

| ID | Vai trò | Quy tắc bắt buộc |
|---|---|---|
| D-T01 | Tiêu đề | Prata; theo loại slide của template: content30pt, cover70pt, section50pt; số section80pt. Proof chỉ dùng content30pt |
| D-T02 | Body và table thường | Roboto12pt theo body template; subheading Prata20pt khi cần. Không tự thêm font mới |
| D-T03 | Graph node / trace | **Roboto12pt mặc định**. Chỉ dùng14pt nếu có lý do, phạm vi cụ thể và phê duyệt được ghi lại. Không có ngoại lệ14pt trong bộ proof này |
| D-T04 | Pseudocode | **Consolas14pt**; giữ native text, không raster hóa |
| D-T05 | Khi nội dung không vừa | Không giảm font hoặc bật shrink-to-fit. Tăng vùng hợp lệ, rút nhãn thành ID kèm key, chia vùng/slide hoặc trình phương án có lý do |

Font theo từng role là ràng buộc riêng; `min_font_size_pt` global không đủ kiểm tra D-T03/D-T04. Size không được thay đổi chỉ vì chữ tràn. `bold=None` trong source không được coi là bằng chứng font regular.

## Color tokens

| ID / token | Fill / màu | Stroke | Ngữ nghĩa |
|---|---|---|---|
| D-C01 background | `#FFFFFF` | — | Canvas |
| D-C02 text | `#000000` | — | Chữ chính trên nền sáng |
| D-C03 muted accent | `#A1A8C0` | — | Điểm nhấn trung tính, rule nhẹ |
| D-C04 soft surface | `#E1E5EE` | — | Header/bề mặt phụ nhẹ |
| D-C05 active | `#BFD3FF` | `#4F7EDC` | Đối tượng/bước đang xét |
| D-C06 error | `#F4C1BF` | `#D46A63` | Đối tượng có lỗi đã được dữ liệu/trạng thái xác định |
| D-C07 unvisited | `#F2D78C` | `#C89A2D` | Đối tượng chưa được thăm theo định nghĩa trace |
| D-C08 visited | `#DADDE7` | `#8C93AA` | Đối tượng đã được thăm theo định nghĩa trace |
| D-C09 result | `#C7DFC4` | `#6FA36A` | Đối tượng thuộc kết quả đã xác định |
| D-C10 neutral graph | `#FFFFFF` | `#5F6980` | Node/edge không có trạng thái semantic |

**D-C11:** Không tạo màu khác. Không hoán đổi các cặp fill/stroke hoặc dùng semantic colors chỉ để trang trí. Một trạng thái phải có nhãn/key hoặc thông tin bảng giúp đọc được ngoài màu. Text mặc định đen; màu stroke không mặc định là màu text.

**D-C12:** Chart/table trung tính trước; nhấn một đối tượng bằng base palette khi mục đích là emphasis, không tự gọi nó là Result/Active. Chỉ dùng semantic palette khi ngữ nghĩa dữ liệu tương ứng tồn tại. Không dùng bảng nhiều màu.

Source template accent1 vẫn trắng. `design-profile.json` dùng primary đen làm default an toàn cho chữ mới, không sửa palette đo được trong manifest. Fallback333333 của extractor không được dùng cho content mới. Những pixel trong decorative pictures gốc không phải quyền tạo thêm màu cho graph/data.

## Geometry và density

**D-G01:** Giữ canvas10×5.625in và title box nội dung `(0.7874,0.4867,8.4252,0.6263)` khi dùng content layout. Dùng tọa độ đo được của layout đã chọn; không xem các `suggested_manual_region` heuristic là vùng trống được bảo đảm.

Proof giữ box và Prata30pt, giữ inset trái/phải≈0.1in nhưng bỏ inset dọc sau khi đo được dấu tiếng Việt cao hơn phần box còn lại. Đây là xử lý geometry có evidence trong báo cáo, không giảm font hoặc tự thay hierarchy.

**D-G02:** Ưu tiên bố cục phẳng, căn trục, khoảng trắng có mục đích. Không thêm dashboard/card-grid hoặc phóng to vòng tròn/table chỉ để lấp canvas. Bố cục hai cột dùng cho graph+state hoặc đối chiếu song song khi cả hai phần vẫn đọc được; thông tin tuần tự không bắt buộc phải ép thành hai cột.

**D-G03:** Graph node phải được tính từ kích thước label thực và padding an toàn; không đặt một đường kính cố định cho mọi trường hợp. Nếu label yêu cầu circle vượt vùng phân bổ, dùng stable ID ngắn và key giữ đầy đủ tên; nếu ID vẫn không vừa, bố trí lại hoặc tách slide. Không đổi dữ liệu để vừa hình.

**D-G04:** Không áp các budget cũ như 10node/6hàng/3cột/4cột thành chuẩn đã duyệt. Tách slide hoặc trình phương án khi chữ ở size quy định không vừa, cạnh/nhãn không còn rõ, hoặc graph+table không còn thoáng. Proof chọn 3 cột vì fixture cụ thể, không biến lựa chọn đó thành giới hạn chung.

## Tham số kỹ thuật của proof, không phải quyết định mới

[design-system-policy.json](../contracts/phase2-proof/design-system-policy.json) lưu palette/roles và tham số sizing. Proof dùng padding8px mỗi cạnh, safety2px, measurement của font thực; đó là cách thực thi yêu cầu padding an toàn, không phải một đường kính chuẩn hoặc cho phép đổi font. Nếu kiểm chứng thất bại, sửa geometry hoặc báo hạn chế, không âm thầm đổi các token đã duyệt.

Nguồn chuẩn hóa máy: [design-profile.json](../contracts/design-profile.json) chỉ dùng field Agent Slides hỗ trợ; semantic role mapping nằm ngoài profile. Phạm vi kiểm tra xem [rule-coverage.md](../contracts/phase2-proof/rule-coverage.md).

## Technical Typography (yêu cầu cập nhật hiện hành)

[TECHNICAL_TYPOGRAPHY_RULES](TECHNICAL_TYPOGRAPHY_RULES.md) bắt buộc phân loại MATH/CODE/PROSE/DATA_LABEL trước build. MATH giữ LaTeX source và dùng SVG vector theo Technical Typography Rules (inline14pt, display20pt, key equation24pt, annotation12pt); CODE dùng Consolas14pt block/12pt inline theo hierarchy. PROSE và DATA_LABEL giữ Prata/Roboto và Node Specification. Đây là bổ sung theo yêu cầu người dùng mới nhất, không mở quyền đổi token thiết kế khác.
