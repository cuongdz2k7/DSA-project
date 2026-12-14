# Visual Storyboard — Family Graph Modeling

## 1. Đơn vị lập kế hoạch và dữ liệu cố định

**Narrative Step là một bước làm thay đổi hiểu biết của người nghe. Slide là phương tiện chứa một hoặc nhiều trạng thái visual.** Một step có thể cần nhiều slide; nhiều step có thể dùng chung một slide nếu vẫn đọc được và giữ rõ tiến trình lập luận.

Storyboard dưới đây giữ hướng đã được chấp thuận:

**Records → nhu cầu truy xuất → graph modeling → ứng dụng truy vấn → điều kiện hợp lệ → tổ chức lưu trữ.**

Bỏ đề xuất mặc định “9 bước = 9 slide”. Số slide chưa được khóa vì chưa có bằng chứng về độ vừa, khả năng đọc và connector routing trên layout thực tế.

### Dữ liệu xuyên suốt

- Người: **A, B, C, D, E, F**.
- Quan hệ: **A→C, B→C, A→D, B→D, C→E**.
- F chưa có quan hệ được ghi nhận.
- Chỉ phản ví dụ được đánh dấu mới thêm **E→A**.

Không bổ sung tên, giới tính hoặc quan hệ khác để phục vụ bố cục.

### Những thành phần được tái sử dụng

1. **Bảng người và bảng quan hệ:** giữ thứ tự hàng ổn định.
2. **Graph nền:** sáu circle, năm connector, một bộ vị trí node xuyên suốt.
3. **Vùng giải thích:** thay câu hỏi, phạm vi hoặc kết luận theo trạng thái.
4. **Bảng kề:** giữ thứ tự A–F khi chuyển giữa hai chỉ mục.

Circle phải đủ chứa ID ở font đã duyệt; connector nối đúng boundary và chiều quan hệ. Vị trí trình bày của ví dụ không được diễn giải thành chính sách xếp thế hệ của implementation.

**Build/reveal trong storyboard là các trạng thái cần nhìn thấy.** Chưa quyết định chúng được triển khai bằng animation hay các slide tĩnh liên tiếp. Khi chỉ đổi highlight, dữ liệu và vị trí đối tượng không đổi.

## 2. Visual Storyboard theo Narrative Step

### N1 — Records đang biểu diễn được điều gì?

**Người nghe cần nhận ra:** dữ liệu đã xác định người và từng quan hệ trực tiếp; ID nối đúng các bản ghi.

- **Visual:** hai bảng native, trình bày phẳng: danh sách ID A–F và năm hàng cha/mẹ–con. Chưa có graph.
- **Đối tượng bắt buộc:** đủ sáu ID, đủ năm quan hệ, tên hai cột “Cha/mẹ” và “Con”.
- **Trạng thái đầu:** hai bảng trung tính.
- **Reveal:** chọn hàng C–E; chỉ ra C và E cũng có trong danh sách người. Chỉ highlight các đối tượng đang được đối chiếu.
- **Trạng thái cuối:** người nghe đọc được một quan hệ cụ thể và hiểu vai trò ID.
- **Tái sử dụng:** đây là bảng nền cho N2 và phần ánh xạ ở N3.
- **Phải hiển thị:** hai bảng và quan hệ đang xét.
- **Nên nói:** “Bản ghi này cho biết quan hệ trực tiếp nào? Nó chưa phải bản tóm tắt toàn bộ tổ tiên của E.”

**Lý do:** bắt đầu từ bằng chứng dữ liệu đang có, không yêu cầu người nghe chấp nhận mô hình trước.

---

### N2 — Truy xuất gián tiếp cần kết hợp những bản ghi nào?

**Người nghe cần nhận ra:** records có thể truy xuất được, nhưng câu hỏi nhiều thế hệ đòi hỏi nối nhiều quan hệ theo người trung gian.

- **Visual:** giữ nguyên hai bảng; bổ sung câu hỏi “Tổ tiên của E đến ông/bà gồm những ai?” và một vùng ghi kết quả suy luận ngắn.
- **Đối tượng bắt buộc:** E, C, A, B; các hàng C–E, A–C, B–C. Các hàng khác vẫn thuộc bảng gốc.
- **Trạng thái đầu:** trạng thái cuối N1.
- **Reveal cần thiết:**
  1. Xét E, tìm hàng C–E.
  2. Xét tiếp C, tìm A–C và B–C.
  3. Chốt các quan hệ vừa nối: E có cha/mẹ C; C có cha/mẹ A, B.
- **Trạng thái cuối:** kết quả đến ông/bà được giải thích bằng ba bản ghi, không chỉ được khẳng định.
- **Tái sử dụng:** toàn bộ bảng N1; giữ hàng và ID tại chỗ.
- **Phải hiển thị:** câu hỏi, phạm vi đến ông/bà và những hàng làm bằng chứng.
- **Nên nói:** cách tìm tiếp phụ thuộc vào người vừa xác định; cần giữ chiều, phạm vi và bằng chứng. Không tuyên bố con người không thể làm thủ công.

**Lưu ý:** đây là minh họa suy luận từ records, không phải execution trace hoặc thao tác của một thuật toán cụ thể.

---

### N3 — Ánh xạ records thành graph có hướng

**Người nghe cần nhận ra:** graph diễn đạt chính những người và quan hệ đã dùng, không tạo thêm dữ liệu.

- **Visual:** đối chiếu records với graph native; sau ánh xạ mới xuất hiện \(G=(V,E)\).
- **Đối tượng bắt buộc:** sáu node ID A–F và đúng năm cạnh; chú giải “cha/mẹ → con”.
- **Trạng thái đầu:** records ở trạng thái trung tính, graph được giới thiệu như một biểu diễn đang xây dựng.
- **Reveal cần thiết:**
  1. Danh sách người tương ứng sáu circle, kể cả F.
  2. Hàng C–E tương ứng connector C→E.
  3. Hoàn tất bốn cạnh còn lại.
  4. Chốt đỉnh, cạnh và \(G=(V,E)\).
- **Trạng thái cuối:** graph đầy đủ, trở thành điểm neo cho những bước sau.
- **Tái sử dụng:** ID và dữ liệu từ N1–N2; vị trí node xác lập tại đây được giữ về sau.
- **Phải hiển thị:** ánh xạ người→đỉnh, quan hệ→cạnh, quy ước chiều.
- **Nên nói:** graph là mô hình logic; không có nghĩa phải xóa records hoặc đổi sang một công nghệ lưu trữ khác.

Trong trạng thái chưa hoàn tất phải có chỉ báo “đang ánh xạ”, tránh khiến người xem tưởng các cạnh chưa hiện không tồn tại.

---

### N4 — Cùng graph hỗ trợ các truy vấn khác nhau

**Người nghe cần nhận ra:** xây dựng gia phả và tìm tổ tiên chung dùng cùng cấu trúc quan hệ nhưng chọn kết quả khác nhau.

- **Visual:** một graph nền giữ nguyên vị trí; vùng câu hỏi và kết quả thay đổi lần lượt.
- **Đối tượng bắt buộc:** đầy đủ graph nền, target/query, phạm vi và bằng chứng liên quan.
- **Trạng thái đầu:** graph trung tính từ N3.
- **Chuỗi trạng thái cần thiết:**
  1. Query tổ tiên E, ba đời tính cả E.
  2. Kết quả A, B, C, E và các cạnh A→C, B→C, C→E; D/F vẫn hiện trung tính, ghi rõ ngoài kết quả.
  3. Reset highlight, đổi sang query E–D trong phạm vi ba đời.
  4. Minh họa bằng chứng qua A, có nhãn “một nhánh chứng minh”.
  5. Bổ sung bằng chứng qua B; chốt tổ tiên chung A, B.
- **Trạng thái cuối:** hai loại kết quả đã được phân biệt; không để highlight của query trước trộn với query sau.
- **Tái sử dụng:** graph N3 và câu hỏi đi lên tổ tiên từ N2.
- **Phải hiển thị:** số đời, hướng truy vấn, tập kết quả và nhãn “minh họa theo contract”.
- **Nên nói:** vì sao D không thuộc nhánh tổ tiên của E nhưng tham gia truy vấn thứ hai; kết luận giới hạn trong dữ liệu và phạm vi được hỏi.

**Không đảo arrowhead của graph để minh họa đi lên.** Dùng mô tả đường truy xuất riêng, chẳng hạn “E → C → A — đọc ngược chiều cạnh lưu”, trong khi graph giữ nguyên A→C→E.

Đây là progressive disclosure của bằng chứng, chưa phải trace tìm kiếm.

---

### N5 — Một cạnh bổ sung có thể làm mô hình tự mâu thuẫn

**Người nghe cần nhận ra:** chu trình có hướng khiến một người trở thành tổ tiên của chính mình.

- **Visual:** biến thể của graph nền, giữ nguyên vị trí node.
- **Đối tượng bắt buộc:** năm cạnh gốc, cạnh bổ sung E→A và đường A→C→E→A.
- **Trạng thái đầu:** graph gốc trung tính, mọi highlight truy vấn đã được xóa.
- **Reveal cần thiết:**
  1. Gắn nhãn “Giả sử thêm quan hệ E→A”.
  2. Hiện connector bổ sung bằng Error, kèm nhãn.
  3. Chỉ ra đường khép kín và hệ quả về tổ tiên.
  4. Phát biểu điều kiện không có chu trình có hướng.
- **Trạng thái cuối:** phản ví dụ được nhận diện là không hợp lệ; sau đó loại cạnh giả định để trở về graph gốc.
- **Tái sử dụng:** graph N3; chỉ biến thể này có cạnh thứ sáu.
- **Phải hiển thị:** tính giả định của cạnh thêm, đường khép kín và kết luận.
- **Nên nói:** DAG xuất hiện để bảo đảm ý nghĩa quan hệ; chưa giải thích cách chương trình phát hiện cycle.

Việc quay lại graph gốc phải rõ ràng, tránh mang cạnh lỗi sang N6.

---

### N6 — DAG hợp lệ vẫn có thể không phải tree

**Người nghe cần nhận ra:** nhiều phụ huynh, các nhánh và thành phần không liên thông không đồng nghĩa có chu trình có hướng.

- **Visual:** graph gốc, lần lượt chú thích các đặc điểm thay vì dồn tất cả nhãn.
- **Đối tượng bắt buộc:** hai cạnh vào C/D, vòng A–C–B–D–A khi bỏ qua hướng và F.
- **Trạng thái đầu:** graph gốc đã khôi phục.
- **Reveal khuyến nghị:**
  1. Đối chiếu hai phụ huynh của C với quy ước cây có gốc hướng ra.
  2. Chỉ ra chuỗi A–C–B–D–A, kèm nhãn “chỉ khép kín khi bỏ qua hướng”.
  3. Chỉ ra F: chưa có quan hệ được ghi nhận.
- **Trạng thái cuối:** người nghe giữ được ba phân biệt: DAG/tree, có hướng/bỏ hướng, không liên thông/không hợp lệ.
- **Tái sử dụng:** graph nền; không cần tạo thêm một cây giả định.
- **Phải hiển thị:** quy ước tree đang so sánh và chú thích về hướng.
- **Nên nói:** không dùng hình có cạnh giao nhau để kết luận có cycle; F không chứng minh người đó không có họ hàng ngoài dữ liệu.

**Không xóa arrowhead khỏi graph chính.** Phần “bỏ qua hướng” là cách đọc được chú thích, không phải thay đổi dữ liệu gốc.

---

### N7 — Tổ chức cạnh thành danh sách con

**Người nghe cần nhận ra:** adjacency list nhóm các quan hệ theo đầu cha/mẹ để truy cập các cạnh đi ra.

- **Visual:** graph nền cạnh bảng `children`, giữ thứ tự A–F.
- **Đối tượng bắt buộc:** đủ sáu hàng và các danh sách: A:[C,D], B:[C,D], C:[E], D:∅, E:∅, F:∅.
- **Trạng thái đầu:** graph trung tính; bảng mới chỉ có hàng ID, được đánh dấu đang xây dựng.
- **Reveal cần thiết:**
  1. Xét A→C, thêm C vào hàng A.
  2. Xét A→D, bổ sung D vào cùng hàng.
  3. Hoàn tất các quan hệ còn lại và các danh sách rỗng.
- **Trạng thái cuối:** bảng đầy đủ, đối chiếu được từng cạnh.
- **Tái sử dụng:** graph và thứ tự ID của bảng người ban đầu.
- **Phải hiển thị:** quy tắc “với cạnh p→c, thêm c vào `children[p]`”.
- **Nên nói:** đây là tổ chức lại cùng quan hệ; không phải mọi cặp người đều được lưu.

Danh sách chưa điền không được dùng ký hiệu ∅ như thể đã xác định rỗng.

---

### N8 — Cùng cạnh tạo được chỉ mục cha/mẹ

**Người nghe cần nhận ra:** hướng truy xuất có thể khác hướng lưu quan hệ; chỉ mục ngược hỗ trợ đi lên mà không đảo dữ liệu.

- **Visual:** graph giữ nguyên; thay vùng bảng chính từ `children` sang `parents`. Giữ một đối chiếu cục bộ cho cạnh C→E.
- **Đối tượng bắt buộc:** `children[C]=[E]`, `parents[E]=[C]`; cuối cùng đủ bảng cha/mẹ A:∅, B:∅, C:[A,B], D:[A,B], E:[C], F:∅.
- **Trạng thái đầu:** bảng con đầy đủ của N7.
- **Reveal cần thiết:**
  1. Nhắc lại nhu cầu tìm cha/mẹ của E.
  2. Cùng cạnh C→E được tổ chức dưới khóa E trong `parents`.
  3. Hoàn tất chỉ mục ngược.
- **Trạng thái cuối:** hiểu hai cách nhóm cùng tập cạnh và việc chọn chỉ mục theo nhu cầu truy xuất.
- **Tái sử dụng:** graph, thứ tự hàng A–F, một dòng đối chiếu từ bảng con.
- **Phải hiển thị:** nhãn “chỉ mục ngược”; cạnh C→E giữ đúng hướng.
- **Nên nói:** vẫn có thể quét records để tìm cha/mẹ; chỉ mục là lựa chọn tổ chức truy cập, không phải quan hệ mới.

Không bắt buộc hiện đồng thời graph và cả hai bảng đầy đủ.

---

### N9 — Bộ nhớ được giải thích từ những gì vừa lưu

**Người nghe cần nhận ra:** bộ nhớ phụ thuộc số đỉnh và tổng mục láng giềng, không phải mọi cặp đỉnh.

- **Visual:** chuyển trọng tâm sang bảng kề và phép đếm; graph có thể được thay bằng dòng tóm tắt dữ liệu.
- **Đối tượng bắt buộc:** sáu ID; năm mục láng giềng trong một chỉ mục; \(n=|V|\), \(m=|E|\).
- **Trạng thái đầu:** chỉ mục đầy đủ từ N8.
- **Reveal khuyến nghị:**
  1. Chỉ phần quản lý các hàng: \(O(n)\).
  2. Chỉ tổng mục láng giềng: \(O(m)\).
  3. Nếu giữ cả hai chỉ mục, số lượt tham chiếu tăng theo hằng số: vẫn \(O(n+m)\).
- **Trạng thái cuối:** kết luận bộ nhớ cùng giả định; nối lại records→mô hình→chỉ mục→truy xuất.
- **Tái sử dụng:** bảng đã giải thích, không vẽ một cấu trúc bộ nhớ mới không có căn cứ.
- **Phải hiển thị:** phạm vi phân tích là graph/chỉ mục, ID hoặc tham chiếu được coi có kích thước hằng số.
- **Nên nói:** không phải số byte chính xác hay bộ nhớ toàn bộ thuật toán. Hai chỉ mục không làm dữ liệu thành mười quan hệ khác nhau.

## 3. Đề xuất slide grouping — chưa khóa số lượng

Các cụm dưới đây là **cụm có khả năng chia sẻ visual**, không phải số slide dự kiến.

| Cụm | Narrative Step | Khả năng nhóm | Điều kiện phải chia |
|---|---|---|---|
| **Records và nhu cầu** | N1–N2 | Có thể dùng cùng canvas qua nhiều trạng thái vì bảng không đổi. | Câu hỏi và phần ghi kết quả khiến bảng khó đọc, hoặc cần giữ một trạng thái suy luận làm mốc riêng. |
| **Ánh xạ mô hình** | N3 | Nên có không gian riêng cho việc đối chiếu records–graph. | Không thể giữ đồng thời ánh xạ và graph đủ rõ; tách lúc minh họa ánh xạ khỏi lúc chốt mô hình. |
| **Ứng dụng truy vấn** | N4 | Cùng graph, thay query và kết quả lần lượt. | Hai loại query hoặc bằng chứng A/B tạo quá nhiều trạng thái cần ghi nhớ; chia tại điểm đổi query hoặc đổi nhánh chứng minh. |
| **Điều kiện và phân biệt cấu trúc** | N5–N6 | Tái sử dụng graph, nhưng cần checkpoint rõ khi trở về dữ liệu hợp lệ. | Cạnh giả định và các chú thích DAG/tree dễ bị lẫn; không dồn mọi đối chiếu vào một hình cuối. |
| **Tổ chức truy cập và bộ nhớ** | N7–N9 | Dùng chung graph/bảng kề; bảng thay đổi theo nhiệm vụ. | Graph cộng hai bảng và phép đếm không còn đọc được; tách phần xây chỉ mục khỏi phần giải thích chi phí. |

### Căn cứ quyết định sau này

Chỉ chốt grouping khi có bằng chứng rằng:

- Font giữ đúng quy định; ID nằm hoàn toàn trong circle.
- Arrowhead, boundary và đường connector đọc được, không đè label.
- Thông tin cần đối chiếu xuất hiện cùng lúc hoặc có điểm neo rõ.
- Không phải đồng thời đọc bảng, học ký hiệu mới và theo dõi thay đổi graph.
- Thay trạng thái không buộc người nghe nhớ một giá trị quyết định đã biến mất.
- Highlight hiện tại không lẫn với kết quả hoặc giả định của bước trước.

Hiện chưa dựng hoặc render nên **chưa kết luận được mật độ thực tế và số slide phù hợp**.

## 4. Hai đánh đổi visualization đáng kể

### A. Records→graph: đối chiếu cùng lúc hay chuyển cảnh?

**Khuyến nghị: đối chiếu đồng thời tại N3**, trước hết với một quan hệ, rồi hoàn tất graph.

- Ưu điểm: người nghe kiểm tra được nguồn gốc từng node/cạnh.
- Đánh đổi: giảm diện tích dành cho graph.
- Phương án thay thế: hai trạng thái liên tiếp, giữ quan hệ đang ánh xạ và ID làm điểm neo. Dùng khi bố cục song song không đủ thoáng; không yêu cầu chuyển động biến hình.

### B. So sánh query: một graph qua nhiều trạng thái hay hai graph cạnh nhau?

**Khuyến nghị: một graph giữ nguyên vị trí, thay query lần lượt tại N4.**

- Ưu điểm: graph lớn hơn và người nghe dễ theo cùng đối tượng.
- Đánh đổi: cần một bản tóm tắt ngắn để đối chiếu hai kết quả.
- Phương án thay thế: hai graph cùng tọa độ tương đối đặt cạnh nhau nếu cần so sánh đồng thời và đã chứng minh đủ khả năng đọc. Không chọn mặc định trên canvas chỉ vì hai query có vẻ phù hợp “hai cột”.

Không dùng hai phương án cùng lúc trong kế hoạch triển khai; lựa chọn cuối dựa trên nhiệm vụ đối chiếu và bằng chứng độ vừa.

## 5. Gate review và những quyết định cần phê duyệt

### Trạng thái cần có nhiều frame

- **Cần nhiều trạng thái:** N2, N3, N4, N5, N7, N8.
- **Nên có reveal để giảm tải:** N1, N6, N9.
- Không trạng thái nào ở đây được gọi là execution trace của implementation.
- Nhiều frame không mặc định đồng nghĩa nhiều slide hoặc animation.

### Các quyết định xin duyệt

1. Giữ một graph nền với vị trí node ổn định, dùng lại qua mô hình, query, phản ví dụ và chỉ mục.
2. Chọn đối chiếu records–graph đồng thời làm phương án ưu tiên, có phương án chuyển cảnh nếu không đủ không gian.
3. Chọn một graph qua nhiều trạng thái cho hai query; chưa mặc định hai graph song song.
4. Duyệt trình tự trạng thái trên; để ngỏ cách triển khai bằng slide tĩnh hoặc build/reveal cho đến khi có quyết định phù hợp.
5. Chấp nhận grouping theo các cụm visual và điều kiện chia, thay cho một tổng số slide cố định.

Storyboard này bổ sung cho Section Plan đang review và thay thế cách đồng nhất “bước/slide” trong bản trước.

:codex-file-citation{path="C:\Users\Cuong\.codex\plans\01a15f3d-0b30-7c62-b217-b0d6fca39e32\01a1600d-1199-7cb2-9c3a-de0994213a57\PLAN.md" purpose="source"}

Các ràng buộc visual và cách chia phần hiển thị/lời nói được đối chiếu với:

:codex-file-citation{path="C:\Users\Cuong\Desktop\DSA\DSA-project\docs\presentation\family-tree-presentation\rules\DESIGN_RULES.md" purpose="source"}

:codex-file-citation{path="C:\Users\Cuong\Desktop\DSA\DSA-project\docs\presentation\family-tree-presentation\rules\VISUAL_RULES.md" purpose="source"}

:codex-file-citation{path="C:\Users\Cuong\Desktop\DSA\DSA-project\docs\presentation\family-tree-presentation\content\GLOBAL_NARRATIVE_STRATEGY.md" purpose="source"}

Chưa sửa file, tạo Slide Specs hoặc PowerPoint. **Dừng tại Visual Storyboard / Section Plan Review Gate.**
