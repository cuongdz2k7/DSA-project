# QA report — Family Graph Modeling prototype v1

**Trạng thái: hoàn thành prototype N1–N3, chờ người dùng kiểm tra PowerPoint và phản hồi.** Bản bàn giao dùng revision r3; r1/r2 là lịch sử chẩn đoán trong .build, không dùng làm sản phẩm.

## Sản phẩm và nguồn

- [prototype.pptx](prototype.pptx): 8 frame tĩnh, native shapes/text/connectors và 13 native tables.
- [Ảnh render](renders/slide-01.png): slide-01.png…slide-08.png, 1920×1080, render từ file PPTX đã xuất và import lại.
- [Danh sách slide/mục tiêu](slide-list.md), [quyết định cần review](review-decisions.md), [fixture](fixture.json), [node specification](node-specification.json), [slides document](slides.json).
- [QA máy](qa-report.json), [visual review](visual-review.json). Chứng cứ chi tiết, schema, build scripts, báo cáo Agent Slides và các revision nằm trong .build/.
- Nguồn nội dung: Section Plan và Visual Storyboard hiện hành; bản sao nguyên bytes trong .build/sources/. Yêu cầu build prototype này là quyền triển khai riêng, không đồng nghĩa duyệt toàn bộ section hoặc N4–N9.
- SHA256 sản phẩm: `1c93132b57d3211af53c12ce6488f75801b90e05a743d9994f1d798bd13b654b`.

## Node Specification đã áp dụng

- Native circle có native text hai paragraph: ID Roboto Bold14pt; Gender Roboto Regular12pt; căn giữa, không shrink-to-fit.
- Ngoại lệ14pt được người dùng xác nhận trực tiếp, giới hạn dòng ID của node trong prototype. VISUAL_RULES được cập nhật; DESIGN_RULES và EDITING_RULES giữ nguyên bytes.
- A/C MALE, B/D FEMALE, E/F UNKNOWN theo lựa chọn người dùng. UNKNOWN vẫn nằm trong fixture; chỉ hiển thị UNK. Gender không mã hóa bằng màu.
- Đường kính tính bằng width/height thực của cả hai dòng, padding và safety; không dùng một đường kính cố định cho mọi node. MALE/FEMALE/UNK có đường kính khác nhau khi measurement yêu cầu.

## Kết quả kiểm chứng

| Kiểm tra | Kết quả |
|---|---|
| Agent Slides preflight | ok=true; cảnh báo optional soffice thiếu |
| Slides document / dry-run | ok=true; 223 operations được lập kế hoạch |
| Agent Slides QA | ok=true; validate/assets pass, unresolved tokens=0 |
| Static package/fixture checks | 518 checks pass, không có failure |
| Text/cell fit trên final import | 263 checks pass, không có overflow theo measurement |
| Finalizer package/layout | pass; 0 findings, 0 layout warnings |
| Native objects | 18 circle node qua 3 frame, 6 graph connector qua 2 frame, 13 native tables |
| Node labels | Hai dòng đúng ID/gender, bold/size đúng; padded text block nằm trong circle |
| Connector | Đúng endpoint shape IDs, ellipse connection sites và arrow ở đầu con |
| Continuity | Bảng frame01–05 giữ vị trí; graph frame06–08 giữ tọa độ/kích thước node bằng EMU |
| Palette/font | Chỉ palette được duyệt, Prata/Roboto; không có chữ dưới12pt |
| Template | 10×5.625in, TITLE_ONLY layout index4, title Prata30pt và title box kế thừa |
| Bảo toàn | Hash template, base, profile, DESIGN/EDITING/CONTENT_RULES và Global Narrative Strategy không đổi |
| Visual QA | Đã xem đủ 8 render riêng lẻ; tiếng Việt đọc được, node labels không tràn |

Contrast đo từ tokens: chữ đen/nền trắng 21.0:1; chữ đen/Active fill 13.98:1; neutral stroke/trắng 5.5:1. Đây không phải kiểm chứng máy chiếu hoặc chứng nhận accessibility toàn deck.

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
