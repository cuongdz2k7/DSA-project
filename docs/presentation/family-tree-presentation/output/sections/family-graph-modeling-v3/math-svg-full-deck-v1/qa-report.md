# QA report — LaTeX→SVG full-deck revision

**Bản PPTX:** `presentation-latex-svg-v1.pptx`  
**Nguồn:** bản finalized của Family Graph Modeling, kết hợp pilot LaTeX→SVG đã duyệt cho slide 15.  
**Kết quả:** đạt kiểm tra cấu trúc và render bằng ArtifactTool; chưa được mở trong Microsoft PowerPoint thực tế.

## Phạm vi đã sửa

- Giữ nguyên 15 slide, nội dung, dữ liệu, graph fixture, thứ tự và thiết kế đã duyệt.
- Chuyển 31 biểu thức trên slide 4–14 sang MathJax SVG; giữ 5 SVG đã có trên slide 15. Tổng cộng **36 biểu thức MATH**.
- Chuyển các ký hiệu `\varnothing` ở adjacency tables sang SVG, bao gồm hàng F trên slide 14.
- Giữ LaTeX source, role, point size, SVG dimensions, baseline, fallback path và hash trong `math-manifest.json` cùng `math-assets/metadata.json`.
- Giữ pseudocode 14 pt và code identifiers 12 pt bằng Consolas; prose/node labels giữ typography hiện hành.
- Bố trí lại các cụm inline có công thức dài để giữ công thức cùng dòng với văn bản và đủ vùng cho phần prose. Không thay đổi kích thước font để ép nội dung.
- Tất cả node, edge, bảng và prose vẫn là native PowerPoint objects. Công thức là SVG picture object có PNG fallback; có thể chọn/di chuyển/scale như ảnh vector trong PowerPoint, nhưng không sửa trực tiếp bằng Equation Editor.

## Danh sách slide

| Slide | Vai trò |
|---|---|
| 1 | Motivation: nhu cầu truy xuất quan hệ gián tiếp |
| 2 | Hai yêu cầu nghiệp vụ của project |
| 3 | Dữ liệu người và quan hệ trực tiếp |
| 4 | Kết quả cần trả về và giới hạn kết luận |
| 5 | Vì sao các bản ghi phải được nối qua nhiều thế hệ |
| 6 | Ánh xạ cùng dữ liệu sang graph |
| 7 | Định nghĩa graph và ý nghĩa hướng cạnh |
| 8 | Phạm vi gia phả cần dựng |
| 9 | Bằng chứng cho kiểm tra hôn nhân cận huyết trong phạm vi project |
| 10 | Phản ví dụ chu trình có hướng |
| 11 | DAG và khác biệt với tree |
| 12 | Vai trò riêng của records, graph và chỉ mục |
| 13 | Adjacency list theo cha/mẹ → con |
| 14 | Chỉ mục ngược để tra cha/mẹ |
| 15 | Độ phức tạp bộ nhớ theo số đỉnh và cạnh |

## QA và bằng chứng

- PPTX là ZIP hợp lệ (`testzip` không tìm thấy lỗi); import và render đủ **15/15 slide** bằng ArtifactTool.
- **36/36** biểu thức có SVG, có LaTeX source trong manifest và được đóng gói kèm SVG object reference; mọi liên kết SVG đều trỏ đến media tồn tại.
- Quét XML slide không còn các ký hiệu/công thức toán mục tiêu dưới dạng text thường (`→`, `⇒`, `∅`, `mathcal`, Big-O).
- Audit Consolas: không phát hiện code run sai font; pseudocode slide 12 ở 14 pt.
- Không có công thức nằm ngoài biên slide. Các bảng vẫn là native PowerPoint tables; graph và connector vẫn là native shapes/connectors.
- XML slide 1–3 và 15 giữ nguyên byte-for-byte so với bản pilot slide 15 làm cơ sở. Thay đổi chỉ nằm ở slide 4–14 cùng quan hệ media cần cho SVG.
- Đã render trước/sau bằng cùng ArtifactTool. Contact sheets và ảnh từng slide được đính kèm trong thư mục `rendered/`.
- Kiểm tra hình ảnh cho thấy công thức hiển thị đầy đủ, inline arrow trên slide 6 còn cùng dòng, bảng trên slide 13–14 không bị sập, và slide 15 giữ pilot đã duyệt.

## Giới hạn còn lại

- Microsoft PowerPoint desktop chưa được chạy trong phiên này; do đó chưa xác nhận trực tiếp mở file, chọn từng SVG, fallback behavior, font substitution hoặc việc sửa công thức bằng Equation Editor. Theo ruleset, SVG là hình vector có thể chọn/chỉnh vị trí, không phải đối tượng Equation Editor.
- ArtifactTool báo một số cảnh báo về tên/face của embedded fonts Roboto và Open Sans trong nguồn. Các cảnh báo này cũng xuất hiện khi render nguồn; ArtifactTool vẫn render đủ slide, nhưng việc hiển thị cuối cùng trên PowerPoint desktop cần được kiểm tra tại máy nhận file.
- Preflight cần LibreOffice/soffice để tạo PDF; `soffice` không có sẵn nên không chạy được kiểm tra PDF độc lập. ArtifactTool là engine render được dùng cho cả before và after.
