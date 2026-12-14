> **Phạm vi Phase 1:** tài liệu phân tích/đề xuất được bảo toàn; không phải ruleset chính thức. Phase 2 chưa thực hiện, chưa có quy tắc nào được phê duyệt bằng việc di chuyển file.

# Visual Analysis — cấu trúc và render

## Phạm vi kiểm tra

Đã đọc package PPTX, theme XML, các placeholder/master/layout, shape/text inventory và render đủ **52/52 slide** bằng `@oai/artifact-tool` 2.8.99. Đã review 5 contact sheets của toàn bộ nguồn và phóng lớn slide 21 (hierarchy), 37 (font/palette). Không có Microsoft PowerPoint/LibreOffice trong môi trường; đây là ảnh render thực từ PPTX qua engine thay thế, không phải screenshot PowerPoint. Không dựng lại slide bằng HTML hoặc ảnh giả.

Nguồn đo: `pptx-evidence.json`, `inheritance-evidence.json`, `all-masters-inventory.json`, `raster-inventory.json`, `theme-xml.json`. Geometry tính inch; 914400 EMU = 1 inch, 12700 EMU = 1 pt. Tần suất XML đếm cả layout/master/resource nên chỉ là inventory, không dùng để suy ra mức phổ biến trên slide nội dung.

## 1. Typography

| Vai trò | Bằng chứng PPTX | Quan sát render |
|---|---|---|
| Title chuẩn | Master1 title placeholder: Prata, `sz=3000`; layout 4 có khung 8.4252 × 0.6263 in | Serif tương phản nét, căn trái, nhiều khoảng trắng phía dưới |
| Body | Master1 body placeholder: Roboto, `sz=1200` | Sans-serif nhỏ, đoạn ngắn trong cột; mẫu 6 nhiều chữ và khá nhỏ khi nhìn toàn slide |
| Heading con | Layout 17 và các layout nhiều cột: Prata `sz=2000` | Heading tách biệt rõ khỏi body sans-serif |
| Cover | Layout0 ctrTitle `sz=7000` | Cover tiêu đề lớn 3 dòng, đặt trái |
| Section | Layout1/25 title `sz=5000`, số `sz=8000` | Số xám tím, title đen ở phần dưới |
| Statement | Layout6/7/26 `sz=6000` | Ít chữ, làm điểm dừng, không chứa giải thích dài |
| Data annotation | Run trên slide20/21/26/29 có Roboto 12 pt, Prata 20/30 pt | Nhãn và dữ liệu nhỏ; chưa là mẫu trace có mật độ cao |

Slide37 xác nhận bằng text rằng font dùng là Prata và Roboto. Theme major/minor là Arial nhưng không quyết định font thực trên placeholder chính. Ngoài ra có Arial, PT Sans, Amatic SC, Proxima Nova, Open Sans, Calibri trong resource/embedded metadata; không tự đưa các font này vào design identity.

Weight: có run bold thật trong bảng/hướng dẫn/credits; nhiều run có `bold=None` do inheritance. Không kết luận mọi run đều regular từ giá trị `None`. Typography rules đề xuất dùng Prata thường, Roboto regular/bold, không synthetic bold cho title.

**Chưa xác định:** phiên bản font chính xác trên máy trình chiếu; khả năng hiển thị mọi dấu tiếng Việt ở font đã nhúng; metric parity với PowerPoint. Log render có cảnh báo mismatch tên/face của `Roboto Medium`, `Open Sans Light` và một face weight; xem `render-errors.log`. Sau khi render lại ngoài sandbox, không còn lỗi ghi font tạm EPERM.

## 2. Color palette và theme inheritance

| Phần | Quan hệ XML | Palette liên quan |
|---|---|---|
| Nội dung chính | master1 → theme3, slide1–34 | dk1 `000000`, lt1 `FFFFFF`, dk2 `A1A8C0`, lt2 `E1E5EE`; accent1–6 đều `FFFFFF` |
| Hướng dẫn/resource | master2 → theme1, slide35–52 | dk1 `0E2A47`, dk2 `869FB2`, lt1/lt2 `FFFFFF`; accent1–6 đều `FFFFFF` |
| Theme khác trong package | theme2 | Có các accent màu sáng; không được chọn làm palette của bài |

Quan sát render phù hợp với các quan hệ trên: slide chính trắng/đen/xám tím; trang resource navy và icon xanh xám. Slide37 hiển thị chính xác 4 swatch `#000000`, `#ffffff`, `#a1a8c0`, `#e1e5ee`. Đây là dữ liệu nằm trong tài liệu, không phải lệnh yêu cầu đổi hệ thống.

Extractor chọn nhầm theme1 cho palette toàn cục. `extraction-raw/` và `extraction-upstream/` giữ kết quả gốc; `resolved_manifest.json` và `template_catalog.json` chính đã được sửa **chỉ palette toàn cục** sang theme3 theo master dùng cho nội dung. Không sửa source PPTX hay theme XML.

## 3. Composition, alignment, margins và spacing

Canvas thực 10 × 5.625 in, tỷ lệ 16:9. Title box phổ biến `(0.7874,0.4867,8.4252,0.6263)`, trục trái 0.7874 và cạnh phải 9.2126. Phần text còn có inset khoảng 0.10 in mỗi cạnh; do đó mép glyph không trùng hoàn toàn mép textbox.

- Layout18 / slide6: hai cột ở x=0.7874 và 5.4633, cùng width=3.7493, y=1.9071; gutter=0.9266.
- Layout17 / slide8: heading/body 2 cột có x=1.7875 và 5.4425, width=2.77; heading y=1.9532, body y=2.5644. Khoảng lùi này khác với layout18, không ép mọi slide vào cùng hai cột.
- Layout20 / slide9: 3 cột x=0.7875/3.7394/6.6913, width=2.5213; heading y=1.8593, body y=2.5811.
- Layout21 / slide10: 2×2 nội dung; layout22 / slide11: 3×2. Những mẫu này ưu tiên label/đoạn ngắn, không thích hợp đồ thị dày.
- Layout2/29 có body y=1.3296, height=0.44; đây là một dòng mô tả dưới title, không phải toàn vùng nội dung.
- Layout16 / slide15 có ảnh trái `(0.78,0.5838,3.1824,4.4573)` và title phải `(4.5677,1.1960,3.8491,1.8130)`.

Render cho thấy trang trí chủ yếu bám góc, có thể tràn mép slide; khoảng trắng trung tâm tạo vùng đọc. Không có bằng chứng cho một baseline grid hay spacing scale duy nhất áp toàn template. Safe area và grid kỹ thuật trong Design System được ghi nhãn [T], không nhận là dữ liệu gốc.

## 4. Shape language và decorative elements

XML chứa rectangles, ellipses, straight/bent connectors, freeforms, arcs/donuts, rounded rectangles và gradients. Chỉ có mặt trong package không đồng nghĩa tất cả thuộc style slide chính: library cuối nguồn có hàng nghìn freeform.

Các line width được khai báo gồm 0.75, 1.5, 2.25 pt và một số giá trị hiếm; ba giá trị này dùng làm nguồn cho hệ viền đề xuất. Không tự suy đường kính hay gradient stop của cầu từ ảnh render.

Các cầu mờ nổi bật ở rìa slide phần lớn là **picture trên layout**: layout0 có 3, layout4 có 2; từng ID/bbox ở inventory. Chúng sửa được vị trí/crop hoặc thay ảnh, nhưng không sửa ánh sáng/gradient bên trong như native shape. Những gradient native trong package vẫn được giữ nguyên; chưa xác nhận chúng là nguồn trực tiếp của từng cầu nhìn thấy.

## 5. Layout patterns và khả năng tái dùng

- Title/section: cover bất đối xứng, divider có số lớn; có biến thể section với ảnh trái.
- Content: một cột ngắn, hai cột prose, hai cột có heading, 3 cột, 2×2 và 3×2.
- Illustration: ảnh toàn slide + caption, ảnh trái + text phải, team photos.
- Comparison/data: tables, matrix, big numbers, percentage circles, timeline.
- Diagram: hierarchy ở slide21 là pattern gần nhất với gia phả. Timeline20/26 hỗ trợ minh họa trình tự nhưng chưa có trạng thái biến.

Đánh giá: nền và kiểu chữ phù hợp bài học thuật toán có sơ đồ đơn giản. Giới hạn chính là body 12 pt nhỏ khi trình chiếu, vùng cột hẹp và thiếu graph/trace layout chuyên biệt. Không cần đổi phong cách để giải quyết các gap này; dùng native composition theo palette có sẵn.

## 6. Editability

| Thành phần | Có thể chỉnh sửa | Hạn chế |
|---|---|---|
| Title/body/nhãn | Native text/placeholder | Cần giữ chain inheritance; theme Arial không đại diện toàn bộ font |
| Diagram slide21 | Native shape/connector/text | Layout4 không chứa sẵn toàn diagram; phải dựng lại nội dung mới bằng objects |
| Timeline20/26 và matrix29 | Native line/shape/text | Không tự đồng bộ dữ liệu thuật toán |
| Table22/28 (và table nguồn slide2) | Native PowerPoint table | Cần tăng size/giảm density nếu dùng trình chiếu kỹ thuật |
| Bar graph23 | Picture | Không có chart series để sửa; phải tạo chart native nếu muốn thay dữ liệu |
| Map19, ảnh người24/27, ảnh minh họa14/15 | Picture / picture placeholder | Crop/replace được, không ungroup thành nội dung pixel |
| Percentage sphere18/30 và cầu trang trí | Picture | Text một số phần nằm riêng, ảnh bên trong không editable |
| Icon library | Nhiều freeform/group native; 675 XML icon trích xuất | Chưa QA từng icon hoặc xác nhận đầy đủ semantic labels |

Không phát hiện native chart trên 52 slide bằng API shape inventory; các “graph” nhìn thấy không vì vậy mà được xem là data-driven chart. Raster inventory được lấy trực tiếp từ `p:pic`, bao gồm picture placeholders; không chỉ dựa vào `shape_type=PICTURE`.

## 7. Master/layout inheritance và giới hạn extractor

Hai master trùng tên nhưng khác part/theme. 31 layout nội dung được catalog bởi CLI; 2 layout resource được bổ sung vào inventory/catalog Markdown. Resolved manifest có 15 archetypes, mỗi loại gắn 31 layout, không có `is_split_panel=true` và không có `color_zones`. Do đó không thể trả một `text_color` theo từng zone từ manifest; giá trị này **không được trích xuất**, không được đoán.

`base_template.pptx` giữ 0 slide, 2 master, 33 layout, 3 theme. XML masters/layouts được reserialize nên không đồng nhất byte, nhưng cây XML gồm tag/attributes/text/children tương đương; theme XML giữ nguyên ý nghĩa. Không có target relationship nội bộ bị thiếu. Đây là kiểm tra cấu trúc, chưa phải kiểm tra mở bằng ứng dụng PowerPoint.

## 8. Bằng chứng hình ảnh

- [Toàn bộ slide1–12](contact-sheet-1.png)
- [Slide13–24](contact-sheet-2.png)
- [Slide25–36](contact-sheet-3.png)
- [Slide37–48](contact-sheet-4.png)
- [Slide49–52](contact-sheet-5.png)
- [Hierarchy — slide21](slide_screenshots/slide_021.png)
- [Font/palette — slide37](slide_screenshots/slide_037.png)

Các ảnh này chỉ là tham chiếu thị giác. Chúng không được chèn làm toàn-slide bitmap để dựng bài thuyết trình.
