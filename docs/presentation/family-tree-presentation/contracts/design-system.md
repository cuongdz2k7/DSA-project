> **Phạm vi Phase 1:** tài liệu phân tích/đề xuất được bảo toàn; không phải ruleset chính thức. Phase 2 chưa thực hiện, chưa có quy tắc nào được phê duyệt bằng việc di chuyển file.

# Design System — Family Tree / Algorithms

Ngày phân tích: 21/10/2026. Trạng thái: **đề xuất cho Phase 1, chờ review trước khi dựng bài**.

## 1. Nguồn và mức độ chắc chắn

- **[E] Extracted**: đo trực tiếp từ package PPTX, placeholder, theme, text style hoặc shape của slide mẫu.
- **[I] Inferred**: quy tắc tổng hợp từ những bố cục lặp lại và ảnh render; không phải thuộc tính được khai báo trong template.
- **[T] Technical extension**: quy tắc mới phục vụ thuật toán/gia phả; cần phê duyệt trước khi áp dụng.

Nguồn là `../templates/template.pptx` tính từ thư mục này. Số slide dưới đây bắt đầu từ 1; layout index bắt đầu từ 0 **trong master nội dung**. Tọa độ là inch, gốc ở góc trên trái, theo thứ tự `(x,y,w,h)`.

Bằng chứng máy đọc: [pptx-evidence.json](pptx-evidence.json), [inheritance-evidence.json](inheritance-evidence.json), [all-masters-inventory.json](all-masters-inventory.json), [theme-xml.json](theme-xml.json). Ảnh: [slide_screenshots](slide_screenshots), 5 contact sheets. Render bằng artifact-tool 2.8.99; chưa đối chiếu bằng Microsoft PowerPoint.

## 2. Identity và visual principles

**[E]** Slide nội dung 1–34 dùng nền trắng, tiêu đề serif Prata và nội dung sans-serif Roboto. Điểm nhấn xám tím nhạt, hình tròn/cầu có chuyển sắc ở rìa và nhiều khoảng trắng. Slide 37 tự ghi Prata, Roboto và bốn màu `#000000`, `#FFFFFF`, `#A1A8C0`, `#E1E5EE`; XML của master nội dung xác nhận các giá trị này. Slide 35–52 là hướng dẫn/tài nguyên nền xanh đậm, không phải mẫu mặc định cho nội dung chính.

**[I]** Giữ hai cấp đối lập: tiêu đề có tính biên tập, phần giải thích ngắn và trung tính. Một slide dành cho một ý hoặc một trạng thái đồ thị. Dùng khoảng trắng và căn hàng để tạo nhóm; không tự thêm hệ thống card, badge hay bảng điều khiển.

**[T]** Với đồ thị, ưu tiên khả năng đọc cạnh/nhãn hơn diện tích trang trí. Nếu thiếu chỗ, chia ví dụ thành nhiều trạng thái; không co cả đồ thị và chữ xuống để nhét vào slide.

## 3. Design tokens

### Màu

| Token | Giá trị | Nguồn / cách dùng |
|---|---|---|
| `canvas` [E] | `#FFFFFF` | Theme3 lt1; nền slide chính |
| `ink` [E] | `#000000` | Theme3 dk1; tiêu đề và body chính |
| `muted-accent` [E] | `#A1A8C0` | Theme3 dk2; số section, timeline, viền diagram |
| `soft-fill` [E] | `#E1E5EE` | Theme3 lt2; bảng và dấu tròn |
| `resource-background` [E] | `#0E2A47` | Theme1 dk1; master tài nguyên, không đưa vào slide chính mặc định |
| `resource-muted` [E] | `#869FB2` | Theme1 dk2; thư viện graphic/icon |
| `theme-accent1..6` [E] | đều `#FFFFFF` | Không dùng trực tiếp làm chữ/connector trên nền trắng |

**[E]** Theme có nhiều palette. `ppt/slideMasters/slideMaster1.xml` → `theme3.xml` là master 31 layout của slide 1–34. Master2 → theme1 có 2 layout và dùng cho slide 35–52. Theme2 có palette màu sáng khác nhưng không được chọn làm nguồn cho bài này. Không đồng nhất tần suất màu XML của thư viện icon với palette slide chính.

**[T]** Trạng thái đồ thị: mặc định fill trắng/viền xám tím; đang xét fill `soft-fill`/viền đen 1.5 pt + nhãn “đang xét”; đã xử lý fill trắng/viền xám tím + dấu kiểm hoặc nhãn “xong”; kết quả viền đen 2.25 pt + nhãn “kết quả”. Không thêm xanh/đỏ/vàng mới và không chỉ dựa vào màu để truyền đạt trạng thái.

`design-profile.json` giữ `primary_color_hex=FFFFFF` đúng accent1. Đây là một bẫy của template: ở Phase 2 phải đặt màu chữ minh thị `ink`, không gọi helper dùng primary để viết trên trắng. Việc đổi primary sang `A1A8C0` cần được duyệt; không đổi theme gốc.

### Font, size và weight

| Cấp | Giá trị đo được [E] | Quy tắc sử dụng |
|---|---|---|
| Cover | Prata, 70 pt; layout 0 | Tối đa 3 dòng theo khung có sẵn; rút tiêu đề trước khi đổi size [I] |
| Section | Prata 50 pt, số 80 pt; layout 1/25 | 1 số + tên section tối đa 2 dòng [I] |
| Content title | Prata 30 pt; master1 title placeholder | Một dòng trong khung tiêu đề, ưu tiên tiêu đề ngắn [I] |
| Subheading | Prata 20 pt; layout 17,20–23 | Tối đa 1–2 dòng; không giả bold [I] |
| Body | Roboto 12 pt; master1 body placeholder | Giá trị bám template; không nhầm 20 pt phổ biến của heading thành body |
| Cover subtitle / divider body | Roboto 16 pt; layout 0/7 | Giữ theo placeholder tương ứng |
| Small source / table example | 10–12 pt ở slide mẫu | Chỉ chú thích phụ; không dùng làm nhãn quan hệ chính [T] |
| Big number / statement | Prata 45/60 pt; layout 24/9/6 | Không dùng cấp này cho body |

**[E]** Nhiều run không khai báo font/size vì kế thừa. Prata/Roboto đến từ placeholder master và override layout; major/minor font trong theme lại là Arial. Vì vậy chỉ dùng theme font hoặc `run.font.name=None` sẽ cho kết luận sai. `bold=None` nghĩa là chưa khai báo ở run, không chứng minh regular. Render cho thấy tiêu đề Prata không cần giả bold; body nhấn mạnh có Roboto bold trong các slide tài nguyên/bảng.

**[T — cần duyệt]** Đối với trình chiếu trên lớp: dùng Roboto 16 pt cho body kỹ thuật, 14–16 pt cho node/table/trace, tiêu đề vẫn 30 pt và subheading vẫn 20 pt. Đây là điều chỉnh khả năng đọc, **không phải size body trích xuất**. Không ghi đè mặc định 12 pt của profile trong Phase 1. Kiểm thử dấu tiếng Việt của Prata/Roboto trên máy trình chiếu trước khi sản xuất; chưa có nội dung tiếng Việt được render trong phase này.

Không tự thêm font monospace cho mã giả. Dùng Roboto với các dòng text native, nhấn từ khóa bằng bold; nếu cần căn cột, dùng table thay vì nhiều dấu cách. Font monospace mới là quyết định bổ sung cần duyệt.

### Spacing và borders

| Token | Giá trị | Phân loại / nguồn |
|---|---|---|
| Slide | 10 × 5.625 in, 16:9 | [E] `presentation.xml/p:sldSz` |
| Title box | `(0.7874,0.4867,8.4252,0.6263)` | [E] layout 4 và nhiều layout nội dung |
| Text inset | khoảng 0.1000 in mỗi cạnh | [E] `bodyPr`: 91425 EMU / 914400 |
| Title → body nhỏ | body y=1.3296, title đáy=1.1130; cách 0.2166 in | [E] layout 2/29; body cao chỉ 0.44 in |
| Two prose columns | x=0.7874/5.4633, w=3.7493, y=1.9071, h=2.3465 | [E] layout 18; gutter=0.9266 in |
| Space scale mới | 0.10 / 0.20 / 0.30 / 0.40 in | [T] Chuẩn hóa khoảng cách cho diagram mới, không nhận là grid gốc |
| Hairline / normal / emphasis | 0.75 / 1.5 / 2.25 pt | [E] Có trong XML; [T] gán lần lượt cho cạnh phụ/cạnh thường/cạnh kết quả |

Không lấy `buSzPts` làm font size của chữ: đó là size bullet. Dùng `defRPr/@sz` hoặc run override. Không lấy safe area mặc định 0.69/1.35 của extractor làm số đo gốc.

## 4. Grid, safe area và density

**[I]** Trục căn chính x=0.7874; cạnh phải x=9.2126, dựa trên khung title lặp lại. Title nằm trong vùng y=0.4867–1.1130. Nhiều nội dung ở y=1.39–5.04; vị trí khác nhau theo layout, không có một body box chung cho tất cả.

**[T]** Technical working area: `(0.7874,1.40,8.4252,3.60)`, đáy 5.00; chú thích ngắn ở y=5.08–5.30 nếu không đè hình nền. Đây là vùng đề xuất; phải kiểm tra footprint hình trang trí của từng layout. Không mặc định cả khung này đều trống. Nếu góc bị cầu trang trí chiếm, thu vùng dùng hoặc chọn layout 10 BLANK rồi bổ sung title native ở đúng trục; không che trang trí bằng ảnh trắng.

**[T]** Một slide giải thích có tối đa 4 ý ngắn; một diagram có tối đa 10 node/3–4 hàng trong khung chuẩn, nhãn tên tối đa 2 dòng, quan hệ 1 dòng. Trace tối đa 6 bước hoặc 6 hàng biến, mỗi slide thể hiện 1 bước đang hoạt động. Đây là budget ban đầu cần kiểm lại sau khi có tên người/thuật toán thật; không có dữ liệu nội dung trong Phase 1 để chứng minh mọi trường hợp đều vừa.

## 5. Decorative elements

**[E]** Hình cầu mờ, cung tròn lớn bị cắt ở mép và nền gradient chủ yếu được đặt dưới dạng **picture trong layout**, không phải tất cả là gradient native. Layout 0 có 3 picture, layout 4 có 2 picture; chi tiết từng picture và bbox ở `all-masters-inventory.json`. Shape ellipse, rect, connector, freeform và một số gradient native cũng hiện diện trong package.

**[I]** Tái sử dụng hình có sẵn ở đúng góc, tỷ lệ, crop và layer. Không vẽ cầu giả bằng gradient mới; không rải cầu vào vùng dữ liệu. Không sao chép toàn slide thành ảnh. Pattern hình nền chỉ tạo bối cảnh; không biến cầu trang trí thành node gia phả vì chúng có ý nghĩa thị giác khác nhau.

**[T]** Technical slides dùng 1 pattern nền có sẵn hoặc BLANK; không nhân số hình trang trí theo số bước/node. Chỉ chọn icon liên quan nội dung từ thư viện đã trích xuất, không dùng cả bảng icon làm ảnh.

## 6. Visual rules cho nội dung kỹ thuật

### Family tree và graph

**[E]** Slide 21 là ví dụ hierarchy: các hộp chữ nhật trắng viền xám tím, marker tròn `soft-fill`, connector phân nhánh; title Prata và mô tả Roboto. Đây là hình mẫu gần nhất, không phải layout gia phả đã hoàn chỉnh.

**[T]** Mỗi người là một node native; tên/ID là text sửa được. Đề xuất node tối thiểu w=1.10, h=0.50 in, padding=0.10; khoảng ngang tối thiểu 0.25 in và hàng cách tâm ít nhất 0.85 in. Nếu nhiều người vượt giới hạn, chia thành tiểu đồ thị, giữ ID tham chiếu thay vì thu chữ.

**[T]** Cạnh có hướng phải thể hiện một quy ước thống nhất và ghi trong legend; đề xuất cha/mẹ → con, ưu tiên đi từ trên xuống. Quan hệ nhiều đường không nhân bản cùng người thành nhiều node để trông giống cây thuần. Dùng connector/đường gấp khúc native, tránh cắt qua node; nhãn đặt trong textbox nền trắng, không giao với đường. Nếu cần cạnh bỏ qua hàng, đi vòng bên ngoài nhánh và ghi chú. Chưa quyết định thuật toán gán hàng/thế hệ; đó là chính sách ngữ nghĩa phải đối chiếu nội dung được duyệt, không suy ra từ topoOrder hay style template.

### Algorithm visualization và trace

**[T]** Giữ vị trí node giữa các bước; chỉ đổi trạng thái và nhãn cần thiết. Mỗi bước có số, thao tác đang thực hiện, dữ liệu trước/sau; không tạo đồ thị khác chỉ để lấp đầy canvas. Queue/stack/visited dùng table hoặc các ô native có ID; thứ tự đọc trái → phải và trên → dưới phải được ghi rõ.

**[T]** Trace đặt 55–60% chiều rộng cho graph, phần còn lại cho bảng biến/trạng thái; title giữ khung chuẩn. Roboto 14–16 pt, tối đa 6 hàng trace; tối đa 3 cột: bước / phần tử / thay đổi. Đánh dấu hàng hiện tại bằng fill `soft-fill` và viền đen, không dùng màu ngoài palette. Chỉ ghi kết quả/độ phức tạp đã có nguồn kiểm chứng ở Phase 2; Phase 1 không xác nhận thuật toán của repository.

### Tables và comparison

**[E]** Slide 22/28 chứa table PowerPoint native, fill nhạt và đường phân cách trắng; slide 28 có hàng tổng màu xám tím đậm hơn. **[T]** Bảng kỹ thuật tối đa 5 cột × 6 hàng nội dung; header 14–16 pt bold Roboto, body 14 pt nếu duyệt readability extension. Cột chữ căn trái, số căn phải; dữ liệu thiếu ghi rõ, không điền giá trị giả. So sánh hai hướng dùng hai cột cân, cùng tiêu chí và cùng đơn vị; không dùng vòng tròn trang trí để biểu diễn độ phức tạp.

## 7. Editability và inheritance contract

1. **[E/I]** Giữ master/layout/theme. Thay text trên slide hoặc dùng native textbox/table/connector trong vùng đã được duyệt; không sửa master trong Phase 1.
2. **[T]** Tiêu đề, nhãn node, cạnh, trace và bảng phải chỉnh sửa riêng trong PowerPoint; group theo đối tượng logic, đặt tên rõ. Cạnh phải liên kết node bằng connection point khi API hỗ trợ; kiểm tra di chuyển node ở Phase 2.
3. **[E]** Picture chỉ sửa được vị trí/crop/thay ảnh, không sửa pixel thành phần như shape. Ảnh graph slide 23 không phải chart; muốn sửa dữ liệu phải dựng chart native ở Phase 2, cần duyệt.
4. **[E]** 675 icon XML được trích xuất; native freeform/group có thể đổi màu/ungroup, không bảo đảm tất cả icon có nhãn nghĩa hoặc thích hợp gia phả. Không dùng số lượng này làm cam kết 675 pictogram khác nhau đã được QA.
5. **[I]** Font phải đi theo chuỗi slide → placeholder layout → placeholder master → theme, với override thực tế. Không áp Arial chỉ vì theme major/minor là Arial.
6. **[T]** Dùng base template zero-slide làm nền kỹ thuật; pattern nội dung ở slide mẫu không tự xuất hiện lại khi thêm slide mới. Ví dụ bảng/diagram nằm trên slide thường phải được dựng native theo catalog; không coi chúng là master layout đã có sẵn.

## 8. Anti-patterns

- Dùng navy/resource palette hay theme2 nhiều màu thay cho bốn màu slide chính.
- Dùng accent1 trắng cho text/connector trên nền trắng; dùng xám tím nhạt cho đoạn văn dài.
- Coi các vùng `visual_inference_no_placeholders` trong manifest là vùng đo được hoặc đảm bảo trống.
- Coi tất cả 31 binding cho mỗi archetype là bố cục đã qua kiểm tra; score 0/allowed không phải phù hợp.
- Chọn layout 2 vì extractor chấm preferred cho chart rồi nhét chart vào body cao 0.44 in.
- Co body xuống dưới 12 pt để chứa bài; nhét full pseudocode/đồ thị lớn vào một slide.
- Thêm card bo góc, gradient mới, bóng đổ node hoặc palette trạng thái không có trong hệ thống.
- Raster hóa text/table/tree/trace để giả thiết kế; gọi biểu đồ dạng ảnh là editable chart.
- Thay font đồng loạt bằng Arial, đổi theme, thêm master layout trước review.
- Gán hàng gia phả hoặc tuyên bố kết quả thuật toán dựa trên hình minh họa.

## 9. Quyết định chờ phê duyệt

1. Duyệt body kỹ thuật 16 pt và label/trace 14–16 pt thay vì body gốc 12 pt.
2. Duyệt semantic states chỉ dùng palette gốc kèm nhãn/viền; không thêm màu trạng thái mới.
3. Duyệt các composition P1–P5 trong `layout-proposals.md` dựng bằng native objects trên layout hiện có; chưa thêm vào master.
4. Chọn giữ primary trắng và đặt màu text minh thị (khuyến nghị giữ nguyên trong Phase 1), hay đổi profile primary sang xám tím khi bắt đầu Phase 2.
5. Duyệt quy ước cạnh/legend và chính sách hiển thị thế hệ sau khi đối chiếu nội dung thuật toán; chưa chốt chỉ từ template.
