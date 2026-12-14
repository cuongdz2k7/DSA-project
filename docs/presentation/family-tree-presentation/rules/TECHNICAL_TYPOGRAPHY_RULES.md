# TECHNICAL_TYPOGRAPHY_RULES — v2.0

Căn cứ: yêu cầu cập nhật Technical Typography Rules và sửa toàn bộ PPTX của người dùng. Bổ sung kỹ thuật cho Design System đã duyệt, không đổi palette, layout identity, hierarchy hoặc Node Specification.

## TT01 — Phân loại trước build

Mỗi text object và table cell phải được phân loại MATH, CODE, PROSE hoặc DATA_LABEL. Nội dung hỗn hợp phải phân loại theo từng run/span, không gán cả câu thành CODE chỉ vì có một identifier. Title/subheading ghi role template riêng. Line/connector không mang text được kiểm tra dữ liệu/geometry theo Visual Rules.

Manifest phải xác định slide/object/cell, source text, thứ tự spans, type, LaTeX cho MATH, code source/provenance khi cần. Lưu trong contract/Specs riêng; không thêm field ngoài schema Agent Slides vào design-profile.json hoặc slides.json.

## TT02 — MATH: LaTeX source, SVG output

- LaTeX là source of truth. Giữ chuỗi LaTeX, renderer/version, vai trò/cỡ chữ, metrics, asset path và SHA-256 trong manifest để tái tạo SVG. OMML không còn là định dạng xuất mặc định.
- Tạo SVG bằng renderer hiểu LaTeX (MathJax SVG trong proof hiện tại). Lệnh/macro không hỗ trợ phải gây lỗi rõ ràng; không xóa lệnh, biến tên lệnh thành chữ hoặc âm thầm đổi ký hiệu. Kiểm tra source và đồ họa sau render.
- Cỡ mặc định: **Inline Math 14pt; Display Math 20pt; Key Equation 24pt; Math Annotation 12pt**. Ghi role cho từng biểu thức; không tự đổi cỡ để lấp khoảng trống.
- Đo kích thước SVG từ viewBox/bounding box và metrics renderer trước khi bố trí. Chuyển sang kích thước vật lý theo cỡ chữ; giữ aspect ratio. Không kéo giãn, crop hoặc scale để lấp vùng trống. Nếu không vừa, bố trí lại cụm nội dung có nghĩa.
- Inline Math phải ở cùng dòng với cụm prose liên quan và căn baseline theo metrics renderer. Nếu cả cụm không vừa, reflow cụm ngữ nghĩa đầy đủ; không tách riêng công thức thành một dòng không có căn cứ.
- Display Math và Key Equation dùng SVG riêng với khoảng cách/hierarchy theo role. Math Annotation dùng 12pt, chỉ ghi chú ký hiệu và không thay lời giải thích cốt lõi.
- SVG trong PPTX là vector image: có thể chọn/di chuyển/đổi kích thước nhưng **không chỉnh trực tiếp bằng PowerPoint Equation Editor**. Không gọi SVG là native equation. Giữ file SVG và metadata tái tạo cạnh PPTX; không rasterize công thức làm đối tượng chính.
- Tách CODE và MATH theo ngữ cảnh: array access/assignment trong code dùng Consolas; định nghĩa tập hợp/Big-O dùng LaTeX SVG.

## TT03 — CODE

Consolas cho code identifiers, enums trong code context và snippets, kể cả nằm trong câu hoặc table. Pseudocode/code block mặc định14pt; inline code/table identifiers dùng cỡ hierarchy xung quanh (body/table12pt). Đo lại run width, giữ indentation và cú pháp; không shrink font. Ví dụ: `children[C]`, `parents[E]`, `personId`, `childrenByParent`.

Pseudocode chỉ thêm khi giải thích cơ chế/quy tắc rõ hơn, không trang trí. Ghi rõ là source code hoặc pseudocode minh họa. Kiểm tra precondition, dữ liệu khởi tạo, hướng quan hệ và cấu trúc lưu theo source/contract; mô hình ID không được gọi là nguyên văn Java lưu edge objects. Không tự thêm thuật toán query hoặc đổi logic.

## TT04 — PROSE và DATA_LABEL

PROSE dùng Roboto; title và subheading tiếp tục Prata theo template. Chỉ identifier được đổi font, không đổi cả câu. DATA_LABEL giữ Node Specification: circle, ID Roboto Bold14pt, Gender Roboto Regular12pt, hai dòng căn giữa; UNKNOWN→UNK chỉ display. Không biến ID đơn lẻ trong node thành công thức hoặc code. Table data labels theo typography12pt đã duyệt; cell chứa code/math áp dụng theo run tương ứng.

## TT05 — Gate và QA

Trước build: đủ classification, LaTeX parse được bằng renderer đã ghi, pseudocode có nguồn/provenance, coverage và quyền triển khai. Sau export: kiểm tra mỗi MATH có SVG vector primary, LaTeX/metadata được giữ, kích thước theo metrics và aspect ratio không đổi; CODE dùng Consolas; PROSE/node dùng Roboto/Prata đúng role.

Render before/after bằng cùng một engine. Kiểm tra glyph/macro, inline baseline, display/key sizing, bounding box, clipping/overflow, alignment, khoảng cách, indentation và bảng. Đối chiếu hash để xác nhận slide ngoài phạm vi không đổi. Nếu PPTX có PNG fallback để tương thích, công bố; SVG vẫn là vector primary asset.

Tách kết quả kiểm tra tự động (LaTeX compile, source/asset/hash, SVG dimensions, package relationships, slide diff, geometry, font và render) khỏi review trong Microsoft PowerPoint. Chỉ tuyên bố đã mở/render/sửa/lưu trong PowerPoint nếu thao tác đó thực sự diễn ra. PowerPoint render và Equation Editor không phải điều kiện để chứng minh file có SVG vector, nhưng trạng thái kiểm tra ứng dụng phải báo riêng. Mọi sửa kỹ thuật phải render/QA lại; công thức và code không được rasterize làm đối tượng chính.

## TT06 — Pipeline LaTeX → SVG-first đã được chốt

Yêu cầu ngày 22/10/2026 thay quyết định OMML-first bằng **LaTeX → SVG-first**. LaTeX là nguồn chuẩn; dùng renderer hiểu LaTeX, đo SVG trước layout, giữ tỷ lệ/cỡ role và căn baseline inline. Chỉ reflow cả cụm có nghĩa khi không vừa; không đẩy riêng inline formula thành dòng.

SVG là vector image trong PPTX, không phải Equation Editor object. Chỉnh sửa công thức bằng cách sửa LaTeX source rồi tái tạo SVG. Giữ LaTeX, metadata, renderer/version, metrics và SVG cạnh PPTX để tái tạo. Không dùng raster thay SVG primary.

Quyết định OMML-first và [Native Math Proof Gate](../content/sections/family-graph-modeling/NATIVE_MATH_PROOF.md) trước đó đã được người dùng thay thế trong yêu cầu ngày 22/10/2026; bộ proof cũ chỉ còn giá trị lịch sử. Các giới hạn kiểm chứng bằng Microsoft PowerPoint vẫn phải được báo riêng, không suy ra từ engine khác.
