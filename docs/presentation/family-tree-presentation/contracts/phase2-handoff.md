# Bàn giao Phase 1 sang Phase 2 — phân tích template

Ngày kiểm tra: **22/10/2026**. Trạng thái: **báo cáo đầu vào để thảo luận Phase 2; chưa ban hành ruleset, chưa thực hiện Phase 2 và chưa tạo slide**.

## Tóm tắt để bắt đầu thảo luận

Template và bộ contracts đủ để bắt đầu thảo luận tiêu chuẩn thiết kế. Nguồn vẫn giữ nguyên hash, base template giữ nguyên thiết kế, các artifact hiện hành đọc được và preflight chạy lại trả **`ok: true`**. Còn 1 warning thiếu LibreOffice; chưa kiểm tra bằng ứng dụng Microsoft PowerPoint.

Template cung cấp hệ chữ **Prata/Roboto**, canvas **10 × 5.625 inch**, palette nội dung **đen/trắng/xám tím**, nhiều layout text và các ví dụ hierarchy/timeline/table native. Chưa có composition hoàn chỉnh cho family graph nhiều đường, graph kết hợp trạng thái hoặc algorithm trace.

Ba điểm cần lưu ý trước khi thảo luận: body gốc là **12 pt**, chưa phải 16 pt; `primary_color_hex` đang là **trắng**; các binding/layout zone suy luận của extractor không được xem là quy tắc thiết kế đã xác minh. Profile hiện có là cấu hình kỹ thuật của Phase 1, không chứng minh người dùng đã phê duyệt typography, density hay policy kiểm tra cho bài mới.

## 1. Phạm vi và cách phân loại bằng chứng

| Nhãn | Ý nghĩa | Giá trị khi bàn giao |
|---|---|---|
| **[E] Extracted / verified** | Đọc từ PPTX/XML, kiểm tra file hoặc đo geometry; ảnh render hỗ trợ đối chiếu | Căn cứ đã xác minh trong phạm vi kiểm tra nêu rõ |
| **[I] Inferred** | Đánh giá cách dùng, mức phù hợp hoặc tổng hợp phong cách từ các slide | Nhận định có căn cứ; không phải thuộc tính bắt buộc của template |
| **[P] Proposed / pending approval** | Phương án cho bài kỹ thuật hoặc quyết định chưa chốt | Chỉ để thảo luận; chưa là quy tắc có hiệu lực |

Nhãn **[P]** tương đương nhóm **[T] Technical extension** trong các tài liệu Phase 1 cũ. Giá trị geometry là `(x, y, width, height)` tính bằng inch; origin ở góc trên trái. Slide number bắt đầu từ 1; layout index bắt đầu từ 0 **trong từng master**. Hai master trùng tên hiển thị nên phải nhận diện bằng part path.

### Đã kiểm tra những gì?

- Kiểm kê và SHA-256 **4.397 file có sẵn** trong `contracts/` trước khi thêm báo cáo/audit mới; xem [handoff-inventory.json](handoff-inventory.json).
- Trong đó: **51 file cấp hiện hành**, **52 screenshots**, **675 XML icon**, **688 file raw extraction**, **39 file history**, **2.892 file runtime/dependency**. Runtime được kiểm kê/hash như dữ liệu bảo toàn; không coi mã third-party là design artifact và không tuyên bố đã review hành vi mọi dependency.
- Parse **64 JSON**, **1.350 XML** (gồm icon đang dùng và bản extraction), đọc/verify **57 PNG** (52 screenshot + 5 contact sheet), kiểm tra UTF-8 và AST của Python helpers; kiểm tra CRC của 2 base PPTX trong contracts. Template nguồn được mở/đối chiếu riêng.
- Đọc các phân tích/báo cáo/schema/correction/validation hiện có; đối chiếu lại master/theme, placeholder styles, geometry, editability và package từ template thật.
- Review lại 5 contact sheet của toàn bộ 52 slide; xem ảnh lớn slide21 và slide37. **Không render lại**, không chạy normalization/extraction, không ghi đè validation cũ.

Kết quả mới: [handoff-audit.json](handoff-audit.json), [handoff-preflight.json](handoff-preflight.json). Các kết quả cũ vẫn giữ nguyên trong `preflight.json`, `phase1-validation.json`, `package-validation.json`, `relocation-validation.json` và `history/`.

## 2. Đặc điểm thiết kế đã trích xuất và xác minh

### 2.1. Nguồn, canvas và inheritance [E]

| Nội dung | Kết quả xác minh | Nguồn |
|---|---|---|
| Template | [templates/template.pptx](../templates/template.pptx), 52 slide | Package nguồn |
| SHA-256 nguồn | `f30578a482eeb84d5de890fe3b64466786c282d81a9bb38c8fa30d7d640e8ad9` | Khớp Phase 1 |
| Canvas | 10 × 5.625 in, 16:9 | `ppt/presentation.xml/p:sldSz` |
| Master nội dung | `/ppt/slideMasters/slideMaster1.xml`, 31 layout, dùng cho slide1–34 | Relationship layout → master |
| Theme nội dung | `/ppt/theme/theme3.xml` | Relationship master1 → theme3 |
| Master tài nguyên | `/ppt/slideMasters/slideMaster2.xml`, 2 layout, dùng cho slide35–52 | Relationship layout → master |
| Theme tài nguyên | `/ppt/theme/theme1.xml` | Relationship master2 → theme1 |
| Theme phụ | `theme2.xml` vẫn nằm trong package | Không được chọn làm palette nội dung chính |
| Base template | 0 slide, 2 master, 33 layout, 3 theme | [base_template.pptx](base_template.pptx) |

**[I]** Identity nội dung chính là nền trắng, tiêu đề serif, body sans-serif, điểm nhấn xám tím, nhiều khoảng trắng và trang trí hình cầu ở rìa. Trang navy cuối nguồn là hướng dẫn/thư viện tài nguyên, không phải bằng chứng rằng bài chính nên chuyển sang nền navy.

### 2.2. Typography [E]

| Vai trò / mẫu | Font và size đo được | Nguồn chính |
|---|---|---|
| Tiêu đề nội dung | Prata, **30 pt** | Master1 title placeholder `defRPr/@sz=3000` |
| Body chuẩn | Roboto, **12 pt** | Master1 body placeholder `defRPr/@sz=1200` |
| Cover title | Prata kế thừa, **70 pt** | Layout0 override `sz=7000` |
| Section title | Prata kế thừa, **50 pt** | Layout1/25 override |
| Section number | Prata kế thừa, **80 pt**, màu dk2 | Layout1/25 placeholder số |
| Subheading | Prata, **20 pt** | Các placeholder heading layout17/20–23 |
| Cover/divider subtitle | **16 pt**, font body theo inheritance | Layout0/7 |
| Big number / statement | **45 hoặc 60 pt** tùy layout | Layout24 / 9 / 6 |
| Chú thích, bảng, label trên mẫu | Có **10–12 pt**; heading dữ liệu có 18/20/30 pt | Run và placeholder tương ứng; không phải một cỡ chung cho mọi data element |

Slide37 tự ghi Prata và Roboto, phù hợp với XML của master nội dung. **Theme major/minor font là Arial** nhưng placeholder overrides xác định Prata/Roboto; không được kết luận font thực chỉ từ theme. `font.name=None`, `size=None` hoặc `bold=None` ở run thường thể hiện chưa khai báo trực tiếp, không có nghĩa là không có font hoặc chắc chắn regular.

**[E]** Có bold thật ở một số run trong bảng/credits/hướng dẫn. **[I]** Prata regular và Roboto regular/bold là cặp dùng phù hợp với mẫu; đây chưa phải danh sách weight được duyệt cho bài mới. Chưa xác minh toàn bộ effective weight của từng run hoặc glyph tiếng Việt trong môi trường trình chiếu.

**[P]** Tăng technical body lên 16 pt và label/table/trace lên 14–16 pt là đề xuất khả năng đọc, **không phải số đo template**. Chưa được áp dụng; profile vẫn `default_font_size_pt=12`.

### 2.3. Màu sắc [E]

| Phạm vi | Theme slot | Hex | Quan sát sử dụng |
|---|---|---|---|
| Nội dung | dk1 | `#000000` | Title/body chính |
| Nội dung | lt1 | `#FFFFFF` | Nền và vùng trắng |
| Nội dung | dk2 | `#A1A8C0` | Số section, timeline, viền/điểm nhấn |
| Nội dung | lt2 | `#E1E5EE` | Fill nhạt trong table/marker |
| Nội dung | accent1–accent6 | đều `#FFFFFF` | Không tạo thành sáu màu trạng thái |
| Tài nguyên | dk1 | `#0E2A47` | Nền navy cuối nguồn |
| Tài nguyên | dk2 | `#869FB2` | Graphic/icon resource |

Slide37 hiển thị đúng bốn swatch nội dung. Tên token như `ink`, `soft-fill`, `muted-accent` trong phân tích là cách đặt tên tổng hợp, không phải tên token gốc trong PPTX.

**[E]** Raw extractor chọn theme1 làm palette toàn cục; contract hiện hành đã sửa sang theme3 dựa trên master nội dung. Raw vẫn được giữ trong `extraction-raw/` và `extraction-upstream/`; xem [contract-corrections.json](contract-corrections.json). Đây là correction dữ liệu, không phải thay phong cách.

**[P]** Dùng palette gốc kết hợp viền/nhãn cho trạng thái thuật toán, hoặc bổ sung palette semantic riêng, là quyết định Phase 2. Chưa có chính sách được phê duyệt.

### 2.4. Layout, alignment và spacing [E]

| Đại lượng | Số đo | Nguồn / giới hạn |
|---|---|---|
| Title box phổ biến | `(0.7874,0.4867,8.4252,0.6263)` | Layout4/11/12 và nhiều layout nội dung |
| Trục trái / phải của box này | x=0.7874 / 9.2126 | Mép textbox; chưa trừ text inset |
| Text inset thường gặp | 91425 EMU ≈ **0.09998 in** mỗi cạnh | `bodyPr`; không chứng minh mọi text shape có cùng inset |
| Body ngắn layout2/29 | `(0.7874,1.3296,8.4252,0.4400)` | Cao 0.44 in, không phải content canvas cho chart |
| Khoảng title → body của layout2/29 | ≈0.2166 in | Đo giữa hai bounding box, không giữa baseline chữ |
| Hai cột prose layout18 | x=0.7874/5.4633, y=1.9071, w=3.7493, h=2.3465 | Gutter ≈0.9266 in |
| Hai cột heading/body layout17 | x=1.7875/5.4425, w=2.7700; heading y=1.9532, body y=2.5644 | Không cùng grid với layout18 |
| Ba cột layout20 | x=0.7875/3.7394/6.6913, w=2.5213 | Heading y=1.8593, body y=2.5811 |
| Ảnh trái layout16 | `(0.7800,0.5838,3.1824,4.4573)` | Picture placeholder; title nằm bên phải |

**[I]** Có các trục căn lặp lại, nhưng không có bằng chứng cho một global baseline grid/spacing scale áp dụng mọi layout. Content zones thay đổi tùy pattern và hình trang trí.

**[P]** Vùng kỹ thuật `(0.7874,1.40,8.4252,3.60)`, spacing scale 0.10/0.20/0.30/0.40 in và các giới hạn density là đề xuất cần duyệt. Các giá trị 0.69/1.35 và `suggested_manual_region` do extractor sinh không được nhận là số đo template hoặc bảo đảm vùng trống.

### 2.5. Visual elements và chuyển động

**[E]** Package có rectangle, ellipse, straight/bent connector, freeform, arc/donut, rounded rectangle và một số gradient native. Nhiều shape thuộc resource library nên tần suất XML không đại diện phong cách slide chính.

**[E]** Các cầu mờ ở rìa thường là **picture đặt trong layout**: layout0 có 3, layout4 có 2; không phải mọi cầu đều là gradient native. Border widths 0.75/1.5/2.25 pt có mặt trong XML. Gán chúng thành cạnh phụ/thường/kết quả là **[P]**, không phải ngữ nghĩa gốc.

**[E]** Không thấy `p:timing` hoặc `p:transition` trong XML của 52 slide nguồn khi audit. Điều này chỉ xác nhận không có các phần tử đó trong nguồn đã kiểm tra; **không thiết lập quy tắc cấm animation** cho bài mới. Animation, build order và phương án bản tĩnh vẫn là quyết định Phase 2.

## 3. Layout hiện có và editability

### 3.1. Phân biệt physical layout với ví dụ nội dung

**[E]** CLI catalog 31 physical layout của master1; inventory đầy đủ xác nhận thêm 2 của master2. Các pattern graph/table/timeline nhìn thấy trên slide thường **không nằm sẵn trong master layout**. Base zero-slide giữ thiết kế/layout nhưng không tự tạo lại hierarchy21 hay table22 khi thêm một slide `TITLE_ONLY`.

Danh sách toàn bộ 33 layout ở **Phụ lục A**. Geometry chi tiết: [layout-catalog.md](layout-catalog.md), [all-masters-inventory.json](all-masters-inventory.json), và dữ liệu audit mới.

### 3.2. Những gì chỉnh sửa được [E]

| Thành phần | Xác minh cấu trúc | Khả năng / giới hạn |
|---|---|---|
| Title/body/nhãn | Textbox hoặc placeholder native | Sửa text/style được; phải xét inheritance |
| Hierarchy slide21 | Shape/text và **12 connector native** | Gần family tree; chưa thử kéo node trong PowerPoint để kiểm tra nối cạnh |
| Timeline20/26 | Shape/text, lần lượt **9/7 connector native** | Sửa các phần tử được; không tự là algorithm trace |
| Matrix29 | Shape/text, 4 connector native | Có thể tham chiếu cho so sánh nhỏ |
| Table2/22/28 | Mỗi slide có 1 native table | Sửa cell/table được; chưa kiểm tra thao tác trong ứng dụng |
| Chart23 | 1 `p:pic`, **0 native chart** | Crop/replace ảnh; không sửa series/data như chart |
| Map19, ảnh14/15, ảnh người24/27 | Picture / picture placeholder | Sửa vị trí/crop/thay ảnh, không sửa nội dung pixel |
| Percentage sphere18/30 | 3/4 picture trên slide | Label có thể tách riêng; sphere không phải editable chart |
| Decorative spheres trong layout | Picture kế thừa | Không chọn/sửa như object slide thường nếu không vào layout/master hoặc tạo bản sao |
| 675 XML icon đang dùng | XML parse được; nhiều freeform/group | Chưa QA từng icon về hình ảnh, ý nghĩa hoặc thao tác ungroup |

**[I]** Editability ở đây là bằng chứng cấu trúc OOXML/API. Không đồng nghĩa đã kiểm thử thao tác chỉnh sửa bằng ứng dụng PowerPoint hoặc rằng mọi object có semantic ID thích hợp cho kiểm tra tự động.

## 4. Những layout/pattern còn thiếu cho gia phả và thuật toán

| Gap [I] | Có thể tham chiếu từ nguồn [E] | Đề xuất đã ghi nhận [P] | Điểm cần duyệt |
|---|---|---|---|
| Family graph có nhiều đường/cạnh bỏ hàng | Hierarchy21, layout4 | **P1:** diagram rộng + legend | Hướng cạnh, hàng thế hệ, một người một node, xử lý cạnh chéo |
| Graph và trạng thái thuật toán đồng thời | Hierarchy21, timeline20/26 | **P2:** graph trái, state table phải | Tỷ lệ vùng, chữ tối thiểu, queue/stack/visited và cách highlight |
| Trace từng bước, trước/sau và invariant | Timeline20/26, table22/28 | **P3:** thao tác + trace table + invariant | Cột/hàng tối đa, trạng thái hiện tại, bước nào tách slide |
| Input/query/output definitions | Hai cột6/8, native tables | **P4:** input trái, query/output phải | Khi nào dùng hai cột; giới hạn số định nghĩa/ví dụ |
| Technical comparison theo cùng tiêu chí | Hai cột8, table22/28, matrix29 | **P5:** bảng so sánh + kết luận ngắn | Tiêu chí và mức density; không suy kết quả thuật toán từ template |

Thông số vị trí cụ thể đã có trong [layout-proposals.md](layout-proposals.md), **chỉ là phương án chưa duyệt**. P1/P2 có mức ưu tiên cao hơn theo nhận định [I] vì nguồn thiếu trực tiếp family graph và state view. Chưa tạo composition mới hoặc thêm master layout.

## 5. Validation, preflight và giới hạn còn lại

### 5.1. Kết quả chạy lại trong đợt bàn giao [E]

| Kiểm tra | Kết quả |
|---|---|
| Hash template | Khớp Phase 1 |
| Hash base | `57fdf5c36b5a45ebc1073485283c696fb9d0e9f8c7660824108dda12d1a55102` |
| Parse/CRC/package | Đọc được; base 0 slide; không có relationship nội bộ thiếu target |
| Masters/layouts/themes | 2/33/3; cây XML thiết kế tương đương nguồn |
| Alias contracts | `template_catalog.json` = `template_layout.json`; `content_layout_catalog.json` = `content_layout.json` theo hash |
| Metadata source/profile/screenshot paths | Đều resolve được ở vị trí mới |
| Profile schema | Không có key ngoài schema; CLI load thành công |
| Migration preservation | 4.343 file gốc còn bytes ban đầu tại vị trí mới hoặc history |
| Resolved archetypes | 15 loại, mỗi loại 31 bindings |
| PNG/XML | 52 screenshot + 5 contact sheet đọc được; 675 icon hiện hành và bản sao extraction parse được |
| Preflight mới | **`ok: true`, 0 error, 1 warning** |

Preflight mới được lưu riêng tại [handoff-preflight.json](handoff-preflight.json), không ghi đè preflight cũ. Lệnh từ project root: `contracts/run-slides.ps1 preflight --project-dir ./contracts --profile ./contracts/design-profile.json --compact`. Dùng upstream cache đã có; không tải tool/dependency mới.

15 archetype là `bar_chart`, `big_number`, `content_bullets`, `content_text`, `executive_summary`, `four_column`, `green_panel_text`, `icon_grid`, `line_chart`, `matrix_2x2`, `pie_chart`, `process_flow`, `table`, `three_column`, `two_column`. Tên `green_panel_text` là taxonomy công cụ, không phải bằng chứng template cho phép màu xanh.

### 5.2. Vấn đề chưa giải quyết / giới hạn phải mang sang Phase 2

| ID | Vấn đề / bằng chứng | Tác động |
|---|---|---|
| U01 | Thiếu `soffice`; preflight báo `OPTIONAL_DEPENDENCY_MISSING` | Không dùng được đường render LibreOffice mặc định. Ảnh hiện có do artifact-tool 2.8.99 render từ nguồn |
| U02 | Chưa mở/QA bằng Microsoft PowerPoint | Chưa xác nhận pixel parity, chỉnh sửa thực, connector sau khi kéo node, hoặc tương thích animation |
| U03 | [render-errors.log](render-errors.log) có mismatch `Roboto Medium`/`Open Sans Light` và face weight | Chưa xác minh metric/weight trên máy trình chiếu hoặc glyph tiếng Việt |
| U04 | Profile primary là `FFFFFF` | Helper dùng primary cho chữ trên nền trắng có thể tạo chữ vô hình; chưa chọn chính sách xử lý |
| U05 | **45 lần** xuất hiện fallback `333333` trong các resolved layout bindings | Đây là fallback ngoài bốn màu nội dung, không phải màu trích xuất. Chưa sửa hoặc chấp thuận nó |
| U06 | Mỗi archetype resolve cả 31 layout; `bar_chart` ưu tiên layout2/29 có body chỉ cao0.44 in | Compatibility/scores là heuristic; preflight không chứng minh các binding phù hợp khi dựng bài |
| U07 | Không có layout được flag split-panel, không có color-zone entries | Không thể lấy `text_color` theo zone từ manifest. Cover0, picture/text16, section25 chỉ được phân loại bất đối xứng bằng review [I] |
| U08 | Profile có `allowed_fonts`, `allowed_colors_hex`, min/max size và các default kỹ thuật | Có cấu hình không đồng nghĩa có approval. Một ngưỡng global không biểu diễn hết title/body/label/chú thích |
| U09 | Density trace chưa thống nhất: `design-system.md` đề xuất tối đa3 cột; P3 trong `layout-proposals.md` ghi4 cột | Phải chốt phạm vi/ngoại lệ trong thảo luận; không tự chọn một giá trị để làm ruleset |
| U10 | Một số tài liệu Phase 1 có câu mang tính chỉ thị và đề cập điền nội dung ở Phase 2 | Chỉ là đề xuất cũ. Theo AGENTS hiện hành, Phase 2 xây ruleset; kế hoạch/nội dung/dựng slide thuộc bước sau, chưa được phép ở đây |

**[E/I]** Preflight xác minh cấu trúc, profile paths và dependency; không chứng minh readability, semantic correctness, editability trong ứng dụng hay chất lượng diagram. Không có deck mới nên chưa có QA deck/overflow/algorithm trace để báo cáo.

Không có ảnh per-layout riêng được tạo; chúng là tùy chọn của skill, không phải artifact bị mất. Source screenshots và geometry inventory là bằng chứng hiện có. Không có native chart để kiểm chứng data editing.

## 6. Các quyết định cần người dùng phê duyệt trong Phase 2

Tất cả dòng dưới đây đều **[P] Pending**. Bản báo cáo này không phê duyệt hoặc cấu hình chúng.

| ID | Câu hỏi cần quyết định | Phương án đã có / cần so sánh | Bằng chứng liên quan |
|---|---|---|---|
| D01 | Typography kỹ thuật dùng size nào theo từng vai trò? | Body gốc12 so với đề xuất16; label/table/trace14–16; ngoại lệ chú thích | Mục2.2; cần kiểm tra readability với nội dung thật sau này |
| D02 | Giữ cặp font và weight nào? Có font monospace cho pseudocode không? | Prata/Roboto đã xác nhận; font mới chưa đề xuất thành chuẩn | U03; việc hỗ trợ tiếng Việt chưa kiểm chứng |
| D03 | State diagram giữ palette gốc hay thêm màu semantic? | Fill/viền/nhãn trong palette gốc hoặc palette bổ sung có ý nghĩa rõ | Mục2.3; cần phân biệt trạng thái cả khi không dựa vào màu |
| D04 | Xử lý primary trắng và fallback333333 thế nào? | Giữ provenance, dùng token minh thị; hoặc đổi profile/ràng buộc ở Phase 2 sau review | U04/U05; không sửa measured theme để giả nguồn có màu khác |
| D05 | Safe area, spacing scale và sai số căn chỉnh được phép? | Đo riêng từng layout; so với proposed technical canvas/spacing | Mục2.4; xác định có được dùng BLANK để tránh decoration không |
| D06 | Khi nào dùng hai cột, toàn-width hoặc tách slide? | So sánh song song, diagram+explanation, hoặc thông tin tuần tự | Đề xuất P1/P2/P4/P5; chưa có policy chính thức |
| D07 | Giới hạn density cho từng loại slide? | Số ý/node/hàng/cột, chiều dài tên/label, chữ tối thiểu, điều kiện tách | Chốt cả bất nhất trace3/4 cột ở U09 |
| D08 | Composition P1–P5 nào được phép? | Native composition trên layout hiện có hoặc yêu cầu thiết kế layout mới sau này | Mục4; duyệt composition không tự cho phép sửa master |
| D09 | Family graph biểu diễn quan hệ như thế nào? | Hướng cạnh, legend, một người một node, cạnh bỏ hàng, label đa quan hệ | Không suy chính sách thế hệ từ topological order hoặc từ phong cách template |
| D10 | Trace thể hiện thao tác và trạng thái thế nào? | State table, vị trí node cố định, bước hoạt động, before/after và invariant | P2/P3; nội dung thuật toán chưa được xác minh trong Phase 1 |
| D11 | Có animation/transition không và bản PDF/tĩnh phải đọc được đến mức nào? | Static state sequence, build animation hoặc kết hợp; trigger/duration cần xác định nếu chọn | Source không có timing/transition trên slide; chưa có animation policy |
| D12 | Editability bắt buộc và ngoại lệ raster? | Native text/table/tree/trace; ảnh chỉ cho illustration/decor có sẵn; quyền sửa master | Mục3; chart23 là ảnh nếu cần tái dùng dữ liệu |
| D13 | Tiêu chí QA và phần nào kiểm tra bằng máy? | Font/color/geometry/schema có thể hỗ trợ tự động; bố cục, quan hệ và hiệu quả animation cần review | U02/U06/U08; phải đối chiếu schema/tool trước khi cam kết coverage |
| D14 | Phạm vi ruleset Phase 2 có gồm CONTENT_RULES không? | Ba file design/visual/editing trước; hoặc mở phạm vi content rules bằng yêu cầu rõ | Bốn file rules hiện đều là placeholder; chưa tự hoàn thiện file nào |

**[I]** Thứ tự thảo luận có ích: typography/readability → grid/density/layout → diagram/state → animation/editability/QA. Đây là agenda gợi ý, không phải workflow mới được ban hành.

## 7. Bộ tài liệu bàn giao để thảo luận trong Chat

Tài liệu chính là báo cáo này. Các nguồn hỗ trợ:

- [Design System analysis](design-system.md): phân tích và đề xuất, chưa phải ruleset.
- [Visual Analysis](visual-analysis.md): cấu trúc/editability/render.
- [Layout Catalog](layout-catalog.md): geometry và mức phù hợp.
- [Layout Proposals](layout-proposals.md): P1–P5 chưa duyệt.
- [Contact sheet1](contact-sheet-1.png), [2](contact-sheet-2.png), [3](contact-sheet-3.png), [4](contact-sheet-4.png), [5](contact-sheet-5.png).
- [Hierarchy sample21](slide_screenshots/slide_021.png), [font/palette sample37](slide_screenshots/slide_037.png).

Không cần upload runtime/cache/icon pack đầy đủ vào cuộc brainstorm. Những số đo bất thường hoặc tranh luận về implementation có thể đối chiếu JSON/XML qua Codex.

**Bàn giao dừng tại đây.** `rules/`, `content/`, `deck/`, `output/` không được chỉnh sửa trong đợt kiểm tra này. Chưa tạo/hoàn thiện ruleset, chưa chuẩn hóa policy sang cấu hình, chưa bắt đầu Phase 2.

## Phụ lục A — Toàn bộ physical layouts

Dữ liệu tên/index/sample/placeholder/picture là **[E]** đọc lại từ PPTX. Mô tả sử dụng là **[I]** từ slide mẫu và geometry. PH = số placeholder native (text hoặc picture); Pic = số picture kế thừa nằm trong layout, không phải số ảnh trên sample slide. Những phần tử nằm trên layout không tự chỉnh được như shape trực tiếp trên slide.

### Master1 — nội dung, theme3, 31 layout

| Index | Tên chính xác | Sample slide | PH / Pic | Mô tả và khả năng chỉnh sửa |
|---:|---|---|---|---|
| 0 | `TITLE` | 1 | 2 / 3 | Cover; title/subtitle native, trang trí raster |
| 1 | `SECTION_HEADER` | 5 | 2 / 5 | Section title và số native, trang trí raster |
| 2 | `TITLE_AND_BODY` | Không có | 2 / 3 | Title/body native; body chỉ cao0.44 in |
| 3 | `TITLE_AND_TWO_COLUMNS` | Không có | 5 / 0 | Title +4 subtitle; không suy dùng được cho mọi two-column content |
| 4 | `TITLE_ONLY` | 18,21,26,28 | 1 / 2 | Title native; các ví dụ diagram/table nằm trên slide thường |
| 5 | `ONE_COLUMN_TEXT` | Không có | 2 / 4 | Title/subtitle native, có trang trí raster |
| 6 | `MAIN_POINT` | 12 | 1 / 3 | Statement lớn native, ít capacity giải thích |
| 7 | `SECTION_TITLE_AND_DESCRIPTION` | 4 | 2 / 7 | Statement/divider title+description native |
| 8 | `CAPTION_ONLY` | 14 | 2 / 0 | Picture placeholder toàn canvas + caption native |
| 9 | `BIG_NUMBER` | 16 | 2 / 1 | Big-number placeholder + subtitle native |
| 10 | `BLANK` | Không có | 0 / 0 | Không có placeholder; phải đặt content native mới nếu dùng sau này |
| 11 | `TITLE_ONLY_1` | 19,22,29,33 | 1 / 2 | Title native; map/table/matrix của sample không nằm sẵn trong layout |
| 12 | `TITLE_ONLY_2` | 20,23,30,34 | 1 / 2 | Title native; chart sample23 là picture trên slide |
| 13 | `BLANK_1_1_1_1_1_1` | 3 | 13 / 4 | Agenda6 mục có placeholder số/nhãn riêng |
| 14 | `BLANK_1_1` | 13 | 2 / 2 | Quote/attribution native |
| 15 | `ONE_COLUMN_TEXT_1` | 7 | 2 / 4 | Một cột text/bullets native |
| 16 | `CUSTOM` | 15 | 3 / 3 | Ảnh trái, title/body phải; có picture placeholder |
| 17 | `TITLE_AND_TWO_COLUMNS_1` | 8 | 5 / 2 | Hai cột heading+body native |
| 18 | `TITLE_AND_TWO_COLUMNS_1_1` | 6 | 3 / 3 | Hai cột prose native |
| 19 | `TITLE_AND_TWO_COLUMNS_1_1_1` | 31 | 3 / 3 | Hai khối text bên trái, decoration phải |
| 20 | `CUSTOM_6` | 9 | 7 / 3 | Ba cột heading+body native |
| 21 | `CUSTOM_5` | 10 | 9 / 2 | Nội dung2×2 native |
| 22 | `CUSTOM_7` | 11 | 13 / 2 | Nội dung3×2 native |
| 23 | `TITLE_AND_TWO_COLUMNS_2` | 27 | 9 / 2 | Labels cho4 người; ảnh người là object trên sample |
| 24 | `CUSTOM_8` | 17 | 6 / 1 | Ba số lớn/subtitle native |
| 25 | `SECTION_HEADER_1` | 25 | 2 / 4 | Section với vùng ảnh/trang trí trái, title/số native |
| 26 | `CUSTOM_3_1` | 32 | 2 / 3 | Thanks/contact placeholders, có credits trên layout |
| 27 | `CUSTOM_9` | Không có | 0 / 2 | Decoration-only; chưa có sample nội dung để đánh giá fit |
| 28 | `CUSTOM_9_1` | Không có | 0 / 2 | Decoration-only; chưa có sample nội dung để đánh giá fit |
| 29 | `TITLE_AND_BODY_1` | 2 | 2 / 3 | Title/body native; table sample2 là object trên slide |
| 30 | `TITLE_AND_TWO_COLUMNS_3` | 24 | 5 / 0 | Team labels native; ảnh người nằm trên sample |

### Master2 — tài nguyên, theme1, 2 layout

| Local index | Tên / part | Sample slides | PH / Pic | Khả năng chỉnh sửa |
|---:|---|---|---|---|
| 0 | `BLANK`, `/ppt/slideLayouts/slideLayout32.xml` | 40–44,46–49,52 | 0 / 0 | Nền resource; native resources hoặc picture nằm trên slide thường |
| 1 | `CUSTOM`, `/ppt/slideLayouts/slideLayout33.xml` | 35–39,45,50,51 | 1 / 0 | Title placeholder native; hướng dẫn/library nằm trên slide thường |

Không chọn layout bằng tên đơn độc vì `CUSTOM`/`BLANK` xuất hiện trên nhiều master. Chưa có editability test tương tác bằng PowerPoint cho bất kỳ layout nào trong đợt bàn giao.
