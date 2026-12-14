# Rule coverage — Phase 2

Ngày22/10/2026. Đây là mapping từ yêu cầu đã duyệt sang kiểm tra, không mở rộng ruleset hoặc cam kết công cụ hiểu toàn bộ ngữ nghĩa thiết kế.

## Cấu hình và checkers

- Agent Slides: [design-profile.json](../design-profile.json), validated theo [schema hiện tại](agent-slides-design-profile-schema.json). Các field chỉ bao gồm schema hỗ trợ; không thêm semantic-role object vào profile.
- Role/semantic/sizing policy: [design-system-policy.json](design-system-policy.json), cấu hình riêng cho checker, **không phải schema Agent Slides**.
- Kết quả OOXML/fixture: [validation.json](validation.json), checker [validate-proof.py](validate-proof.py).
- Đo text trên exported/reimported layout: [text-fit-validation.json](text-fit-validation.json), checker [validate-render-text.mjs](validate-render-text.mjs).
- Native package/table/chart/workbook/import checks: [finalizer-validation.json](finalizer-validation.json).
- Visual review: [visual-review.json](visual-review.json). Application test PowerPoint chưa thực hiện.

## Bảng kiểm tra

| Rule | Tự động trong bộ proof | Giới hạn / phần phải review |
|---|---|---|
| D-T01/02, D-T03, D-T04 | Đọc native run font/size theo role; graph/trace12, code14, title30 | Family tag không chứng minh glyph; đã bổ sung actual-font measurement/render review, chưa PowerPoint |
| D-T03 ngoại lệ14 | Policy không có ngoại lệ; proof không dùng14 cho graph/trace | Checker không tự phê duyệt lý do. Nội dung thực muốn14 phải có record người dùng |
| D-T05 | Không có `normAutofit`/shrinkText; không phát hiện overflow ở79 text/cell | Không so sánh lịch sử biên tập ở mọi tương lai; phải review nội dung khi sửa |
| D-C01…C10 | Profile đúng15hex; so sánh node fill/stroke với state và fixture | State có đúng dữ liệu thật không cần xác minh nguồn. Proof là synthetic fixture |
| D-C11 | Pairing đúng; label/legend/state table cùng mapping; black text contrast được tính | Ý nghĩa màu trên dữ liệu mới và phân biệt bằng mắt cần review |
| D-G01 | Canvas đúng10×5.625; title font/position theo mẫu | Tính nhất quán thẩm mỹ được review bằng ảnh; chưa pixel parity PowerPoint |
| D-G03, V-G01/G03/G04 | Circle width=height; actual-font measurement; padded text rectangle nằm trong circle; long label giữ ID/key | Measurement engine có thể khác PowerPoint. Không bảo đảm mọi tên tương lai với mọi fontfile |
| V-G02/C02 | Không có gradFill/effect/3D trên node/chart mới | Không áp cấm vào decorative picture kế thừa nguyên gốc |
| V-G05/E-N04 | Native stCxn/endCxn ID và connection sites chính xác; arrow ở target | Chưa kéo node/reroute/save/reopen trong PowerPoint. Routing đọc dễ hay rối còn cần visual review |
| V-G06/A04 | Exact edge set, table rows và trace state; chạy độc lập2snapshot BFS fixture | Không xác nhận thuật toán hoặc validator Java trong repository |
| V-A03 | EMU position/size cùng ID bằng nhau ở hai frame | Chỉ chứng minh cho cùng graph fixture trong proof |
| V-T01/T02 | Native table, padding nhỏ và horizontal rule shapes; state highlight hàng active | “Compact/thoáng” là phán đoán visual, chưa có score tự động toàn diện |
| V-C01/C03 | Native chart base palette; category/value bằng fixture; table cùng số; workbook/cache được finalizer đối chiếu | Không là benchmark; emphasis có phù hợp câu chuyện thật không cần review |
| E-N01/02/03 | Native ellipse/text/connector/table/chart; không có slide-owned raster; names match convention | Editability cấu trúc, chưa thao tác trong app |
| E-P01/P05 | Source/base/contracts trước đó giữ hash, trừ profile được phép cập nhật; content/deck/output giữ hash | Không kiểm soát hành động ngoài phạm vi file được ghi nhận |
| E-V01 | Profile load bằng CLI schema/Pydantic; preflight pass | Preflight không kiểm tra role font, circle hoặc routing; cần checker riêng |
| D-G02/G04, V-Q01 | Render đủ4slide, kiểm tra từng ảnh đầy đủ | Quyết định tách slide, whitespace, khả năng đọc trên máy chiếu vẫn cần người review |

## Những quy tắc chưa tự động hóa đầy đủ

1. Chất lượng bố cục Technical Editorial Minimalism, mức độ “thoáng/không phình to”, và khi nào nên tách slide.
2. Lý do đủ mạnh cho ngoại lệ14pt và việc phê duyệt ngoại lệ đó.
3. Tính đúng đắn của dữ liệu/logic thuật toán ở nội dung thực tương lai; proof chỉ đối chiếu synthetic fixture.
4. Hiệu quả ngữ nghĩa của trạng thái màu, khả năng phân biệt trên máy chiếu và đối với người nhìn khác biệt màu.
5. Khả năng chỉnh sửa/drag connector và save/reopen trong Microsoft PowerPoint.
6. Metric/glyph parity giữa renderer và PowerPoint, animation/transition trong ứng dụng.

## Diagnostic contrast

Black text trên semantic fill đạt **13.23–15.48:1**. Stroke so với fill ở các pair chỉ **1.83–2.61:1**; các pair không đạt diagnostic3:1 nếu xem đường biên là thành phần độc lập cần mức đó. Stroke Unvisited/Result trên trắng lần lượt2.59/2.95:1. Đây là điểm cần review, không phải quyền đổi palette đã duyệt.

Checker giữ nguyên tokens. Proof bổ sung legend, text và bảng để trạng thái không chỉ dựa vào màu. `validation.json:ok=true` nghĩa là các ràng buộc triển khai đã kiểm tra pass; **không có nghĩa tất cả tiêu chí accessibility/application/visual đều được tự động chứng minh**.
