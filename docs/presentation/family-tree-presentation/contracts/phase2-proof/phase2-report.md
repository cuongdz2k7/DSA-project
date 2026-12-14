# Phase 2 — Implement & Validate Design System

Ngày22/10/2026. **Hướng thiết kế đã được người dùng phê duyệt; triển khai và kiểm chứng đã hoàn tất trong phạm vi proof. Dừng tại Design System review gate để review kết quả. Không thực hiện Phase 3.**

## 1. Artifact hiện hành

| Artifact | Vai trò |
|---|---|
| [DESIGN_RULES.md](../../rules/DESIGN_RULES.md) | Technical Editorial Minimalism, typography roles, palette, geometry và policy khi thiếu chỗ |
| [VISUAL_RULES.md](../../rules/VISUAL_RULES.md) | Circle graph, semantic state, trace, compact tables và neutral comparison charts |
| [EDITING_RULES.md](../../rules/EDITING_RULES.md) | Native objects, naming, bảo toàn dữ liệu, ngoại lệ và review gate |
| [design-profile.json](../design-profile.json) | Agent Slides profile đúng schema |
| [design-system-proof-v4.pptx](output/design-system-proof-v4.pptx) | PowerPoint kiểm chứng cuối,4slide |
| [renders/v4](renders/v4/) | 4PNG render từ chính file PPTX cuối, kèm full layout JSON |
| [validation.json](validation.json) | 234 phép kiểm tra cấu trúc/fixture/metric; không có failure |
| [text-fit-validation.json](text-fit-validation.json) |79 text/cell dùng font thực được đăng ký, không overflow theo phép đo |
| [finalizer-validation.json](finalizer-validation.json) | Package/layout/font policy/native table/chart/workbook và re-import checks |
| [rule-coverage.md](rule-coverage.md) | Mapping rule→check và phần chưa tự động hóa đầy đủ |
| [visual-review.json](visual-review.json) | Record review từng slide cuối và giới hạn application test |
| [design-system-policy.json](design-system-policy.json), [fixture.json](fixture.json), [measurement-evidence.json](measurement-evidence.json) | Tokens/roles, dữ liệu mẫu và sizing evidence |
| [baseline.json](baseline.json), [profile-change.json](profile-change.json), [preflight.json](preflight.json) | Provenance, thay đổi profile và preflight mới |

Các script build/check và revision trước được giữ để tái lập/chẩn đoán. `CONTENT_RULES.md` vẫn placeholder; không tạo kế hoạch, specs nội dung, `deck/slides.json` hoặc output của full deck.

## 2. Chuẩn hóa theo hướng đã duyệt

- Giữ Prata/Roboto; title nội dung30pt, body12pt và graph/trace **Roboto12pt**. Không dùng ngoại lệ14pt cho graph/trace.
- Pseudocode **Consolas14pt**. Không shrink-to-fit hoặc tự hạ size để nhét chữ.
- Giữ4base colors, thêm đúng10hex cho5semantic fill/stroke pair và neutral stroke5F6980, không thêm màu khác.
- Node chính là native circle, flat fill và viền1pt. Circle size được tính từ **label metric thực + padding**, không chọn một đường kính cho mọi label. Proof có10 đường kính đo khác nhau, khoảng43.212–64.031px (≈0.450–0.667in).
- Tên dài “Nguyễn Thị Minh Châu” dùng display ID G06 và key giữ tên đầy đủ. Không đổi quan hệ để làm đẹp.
- Trace có hai snapshot để kiểm chứng cùng ID giữ vị trí. State table chỉ highlight current row; graph có semantic state cùng ý nghĩa.
- Chart native dùng muted accent cho các cột bình thường và black cho emphasis; table header nhẹ, hàng compact, horizontal rules. Không semantic rainbow,3D/shadow/gradient dữ liệu.

Profile chuyển primary trắng→đen để helper mặc định không tạo chữ trắng trên nền trắng. `allowed_fonts` thêm Consolas; `allowed_colors_hex` đúng15màu, default12/min12/max80. Đây là **cấu hình cho nội dung mới**, không sửa theme accent1 hoặc dữ liệu trích xuất trong `resolved_manifest.json`. Role mapping được lưu ngoài schema Agent Slides. Xem before/after tại `profile-change.json`.

## 3. Nội dung và nguồn của proof

1. **Family tree:**6node,5edge, đủ Active/Error/Unvisited/Visited/Result và một node neutral. Error gắn với bản ghi fixture ngày31/02/2000 không hợp lệ; quan hệ graph vẫn giữ nguyên.
2. **Trace bước1:** graph4node/4edge; A Active, queue rỗng sau dequeue; state table và pseudocode.
3. **Trace bước2:** cùng graph, A Visited/B Active, queue C. Định nghĩa fixture: Unvisited là chưa lấy ra xử lý, nên một node trong queue có thể chưa được xử lý. Một runner fixture độc lập đối chiếu2snapshot; đây không phải thực thi Java project.
4. **Table/chart:** cùng categories A/B/C và values8/5/7, đơn vị lượt giả lập. Native chart có embedded workbook snapshot từ literal fixture và cache khớp. Không có benchmark hoặc kết luận hiệu năng thật.

Proof không là dàn bài hay nội dung chính thức của bài trình bày tương lai. Bộ4slide chỉ nhằm kiểm tra design system.

## 4. Validation đã chạy

| Hạng mục | Kết quả / phạm vi |
|---|---|
| Profile và preflight | `ok:true`, 0error,1warning thiếusoffice; schema CLI hiện tại load thành công |
| Package/finalization | Pass,4slide,10×5.625in; fonts Prata/Roboto/Consolas; final file re-import thành công |
| Font theo role | Graph/trace/table12pt, code14pt, content title30pt; không có graph14pt exception |
| Native editability |14node shapes trên4slide,13graph connectors,3tables,1chart; không rasterize graph/table |
| Circle containment | Mọi padded label rectangle nằm trong circle đã export, có safety margin; ID/key không mất dữ liệu |
| Text overflow |79 text/cell không tràn theo actual-font metric trên reimported layout; không có shrinkText |
| Coordinates | Cả position và size của node trace giữ nguyên chính xác theo EMU giữa2frame |
| Connectors | Endpoint ID và connection site đúng circle mong muốn, arrow ở target; edge set khớp fixture |
| Semantic colors | Đúng từng fill/stroke pair và state fixture; chart chỉ base palette |
| Table/chart values | Categories/values khớp fixture, không đổi giá trị; embedded workbook/cache được finalizer kiểm tra |
| Source/provenance | Template/base/contracts Phase1 giữ nguyên hash, ngoại trừ profile được yêu cầu cập nhật; content/deck/output giữ nguyên |
| Visual QA | Đã xem riêng từng PNG cuối ở1920×1080: dấu tiếng Việt rõ, label nằm trong circle, không thấy clipping/overlap; chart có đủA/B/C; layout phẳng, có khoảng trắng và source decorations kế thừa |

**234checks pass** chỉ là kết quả của phạm vi checker, không chứng minh mọi tiêu chí thị giác hoặc ứng dụng. Finalizer arithmetic không báo verified tổng số liệu không tồn tại: table fixture không có total; custom checker đối chiếu từng giá trị8/5/7 thay vì suy tổng.

## 5. Điều chỉnh kỹ thuật trong quá trình kiểm chứng

Không đổi palette/font/data đã duyệt.

1. Import base zero-slide có default canvas1280×720. Proof đặt minh thị960×540px, tương đương10×5.625in, để giữ source dimensions. Bản sai kích thước không được giao.
2. Native line config cần `style:solid`; đã chuẩn hóa API input, không thay đổi hướng thiết kế.
3. Chart bản đầu thiếu category labels trong render. Đã dùng native column chart để hiện đúngA/B/C và giữ giá trị8/5/7. Trace dùng ID nhất quán giữa graph và table.
4. Font measurement phát hiện Prata tiếng Việt có glyph height45–50px ở30pt, trong khi title box sau inset dọc chỉ còn40.92px. **Giữ title box/font30pt, bỏ inset trên/dưới ở proof; giữ inset trái/phải theo template.** Kết quả79 text/cell fit. Đây là thay đổi spacing kỹ thuật có lý do để review, không hạ font hoặc nới canvas.

v4 là bản review cuối; v1/v2/v3 là lịch sử, không dùng làm bản giao hiện hành.

## 6. Contrast và phần cần review

| State | Black text / fill | Stroke / fill | Stroke / white |
|---|---:|---:|---:|
| Active |13.98:1|2.61:1|3.93:1|
| Error |13.23:1|2.19:1|3.48:1|
| Unvisited |14.87:1|1.83:1|2.59:1|
| Visited |15.48:1|2.25:1|3.06:1|
| Result |14.78:1|2.08:1|2.95:1|

Chữ đen trên semantic fill rõ và đạt diagnostic4.5:1 cho normal text. Đường biên riêng so với fill đều dưới3:1; Unvisited và Result stroke trên white cũng dưới3:1. **Giữ nguyên palette được duyệt**, có text/legend/state table hỗ trợ. Không tuyên bố đạt toàn diện một chuẩn accessibility hoặc rằng3:1 là điều kiện người dùng đã yêu cầu. Đây là số đo cần anh review trên môi trường trình chiếu, không phải lý do tự đổi màu.

## 7. Giới hạn chưa thể tự động kiểm tra hoặc chưa thực hiện

- Chưa kiểm chứng bằng **Microsoft PowerPoint**: không có app khả dụng tại các vị trí cài đặt đã kiểm tra. Chưa kéo node/reroute connector, sửa table/chart data hoặc save/reopen trong ứng dụng.
- Renderer dùng artifact-tool2.8.99, giải mã font nhúng từ template và Consolas cài trên Windows. Có các warning tên/face của font nhúng nguồn (`Roboto Medium`, `Open Sans Light` và một face weight). Prata/Roboto/Consolas đã đăng ký và ảnh tiếng Việt được review, nhưng chưa chứng minh metric parity với PowerPoint/máy chiếu khác.
- Native OOXML và connector references chứng minh cấu trúc chỉnh sửa được, không thay cho interaction test trong PowerPoint.
- “Thoáng”, “không phình to”, thời điểm tách slide và tính đúng nghĩa trên dữ liệu thật cần người review. Không thêm arbitrary node-count budget hoặc quy định font nhỏ hơn.
- Proof tĩnh không xác định animation policy cho toàn bộ bài. Chưa có14pt graph/trace exception được duyệt.
- Không xác nhận thuật toán/validator/benchmark của Java project; tất cả ví dụ là synthetic fixture.

## 8. Design System review gate

Anh cần review **bản proofv4** và ba rules files đã chuẩn hóa. Hai điểm cần chú ý cụ thể:

1. Chấp nhận cách giữ title geometry/font nhưng bỏ vertical inset để dấu tiếng Việt fit; hoặc yêu cầu một phương án spacing khác có cùng font và dữ liệu.
2. Xem khả năng nhận diện stroke của palette hiện tại trên máy chiếu. Chưa đề nghị đổi màu cụ thể và chưa thay đổi palette; nếu cần điều chỉnh phải có yêu cầu/phê duyệt mới.

Kiểm chứng trong PowerPoint là phần còn thiếu về môi trường, không được ghi là đã pass. Khi có app, dùng bản sao proof để thử edit/drag/save/reopen và đối chiếu lại ảnh.

**Dừng tại review gate. Không thực hiện Phase 3, không tạo full deck, không triển khai CONTENT_RULES hoặc kế hoạch nội dung.**
