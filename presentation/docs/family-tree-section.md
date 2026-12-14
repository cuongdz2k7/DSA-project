# Family Tree: kế hoạch DP theo topo đã triển khai trên slide

## Phạm vi và trạng thái

Theo quyết định mới của người dùng, phần presentation chuyển từ BFS sang quy hoạch động trên DAG. HTML/JavaScript mô phỏng phương án mới; Java và contract ngoài presentation chưa được sửa. Quy tắc nhãn và kết quả mức trong các fixture vẫn giữ nguyên. Phương án này thay thế phần kế hoạch BFS trước đây.

## Mạch giải thích và visual

| Vị trí | ID | Cách triển khai |
|---|---|---|
| 34 | family-pipeline-overview | Topo tạo thứ tự → Builder truyền tập mức → Labeler ánh xạ → bố trí |
| 35 | family-builder-method | Hybrid: graph theo hàng + bốn bước ngắn, minh họa P05 nhận hai mức |
| 36 | family-dp-order | Hybrid: graph phụ thuộc + hai chiều quét và công thức; dải topo chỉ ID đang xét |
| 37 | family-builder-trace | Sân khấu DP: graph cố định, bảng mức ổn định, dải topo và phép hợp tập |
| 38 | family-label-rules | Quy tắc nhãn giữ nguyên |
| 39 | family-label-trace | Tiêu thụ tập mức do DP tạo, giữ nhiều nhãn |
| 40 | kahn-family-tree | Chọn tầng xa target nhất, không nhân bản người |

Graph ở phần DP được bố trí sẵn theo cấu trúc DAG để dễ theo dõi. R1–R4 chỉ là hàng minh họa, chưa phải tầng quan hệ hay output query. Mỗi node giữ ID và giới tính. Trong trace, tọa độ không đổi; điểm sáng đi từ nơi cung cấp tới nơi nhận dữ liệu. Màu xanh đánh dấu phần đã xong, cam đánh dấu đang xử lý. Bảng chỉ có animation vào slide; mỗi bước chỉ đổi số liệu và highlight.

## Trạng thái và khởi tạo

- Target là \(t\); số đời là \(k\); giới hạn cạnh mỗi hướng là \(D=k-1\).
- \(L(v)\) là **tập** độ lệch quan hệ của người \(v\) so với target.
- Khởi tạo \(L(t)=\{0\}\); các người khác có tập rỗng.
- Giữ mọi mức phân biệt, không lấy riêng mức nhỏ nhất hoặc lớn nhất. Chọn mức xa nhất chỉ thuộc bước hiển thị sau cùng.

## Hai chiều truyền

Với cạnh cha/mẹ \(p\to c\):

### Hậu duệ: quét topo thuận

\[
L(c)\leftarrow L(c)\cup\{\ell-1\mid\ell\in L(p),\ |\ell|<D\}.
\]

Mọi cha/mẹ đứng trước con. Khi tới một người, mọi đỉnh có thể truyền trực tiếp cho người đó đã được xử lý; tập mức của họ đã đủ để truyền tiếp.

### Tổ tiên: quét topo ngược

\[
L(p)\leftarrow L(p)\cup\{\ell+1\mid\ell\in L(c),\ |\ell|<D\}.
\]

Mọi người con đứng trước cha/mẹ trong thứ tự đảo. Khi tới một phụ huynh, tất cả người con đã truyền xong. Với target P08, dải quét là P08, P07, P06, P05, P04, P03, P02, P01. P05 nhận mức 1 từ P08 và mức 2 qua P07 **trước** khi P05 truyền tiếp.

Mũi tên lưu trong graph luôn từ cha/mẹ tới con. Điểm sáng của lượt tổ tiên chạy ngược mũi tên để minh họa chiều truyền dữ liệu.

## Thuật toán theo bước

1. Lấy topoOrder hợp lệ; lập chỉ mục người con và phụ huynh.
2. Khởi tạo tập mức từ target, chọn thứ tự quét và hướng truyền.
3. Đi qua từng ID trong dải. Tập rỗng thì không truyền; vẫn tiến con trỏ.
4. Với từng cạnh áp dụng, dịch mọi mức còn trong biên và hợp vào tập của đỉnh nhận. Ghi cạnh dù mức mới đã tồn tại để không mất quan hệ.
5. Sau khi truyền hết, đánh dấu đỉnh hoàn tất rồi sang ID tiếp theo. Không có queue hay visited theo mức như phương án BFS cũ.
6. Lọc topoOrder gốc theo người có mức, giữ các cạnh đã truyền; tạo dữ liệu đầu vào cho Labeler.

BOTH thực hiện hai lượt với hai bảng mức độc lập, mỗi lượt khởi tạo lại target. Cuối cùng hợp mức và cạnh. Không dùng mức dương từ lượt tổ tiên để lan sang người con trong lượt hậu duệ, nên không kéo thêm anh chị em hoặc đồng phụ huynh.

## Lý do đúng và giới hạn

Bất biến: trước khi xử lý một đỉnh, tập mức theo hướng đang xét đã chứa đủ mọi độ dài đường hợp lệ từ target tới đỉnh ấy. Thứ tự topo (hoặc đảo topo) bảo đảm mọi đỉnh phụ thuộc đã xử lý trước; phép dịch mức nối thêm đúng một cạnh, phép hợp giữ mọi khả năng và khử mức trùng. Mức ở biên vẫn được giữ nhưng không truyền tiếp.

Với các tập hash và \(D\) là giới hạn cạnh, mỗi đỉnh có tối đa \(D+1\) mức trong một lượt. Cận thời gian tổng quát là \(\mathcal{O}((|V|+|E|)(D+1))\), bộ nhớ \(\mathcal{O}(|V|(D+1)+|E|)\). Không áp nguyên chi phí tuyến tính của Kahn cho phép truyền tập mức. Chi phí sao chép snapshot/animation không nằm trong phân tích thuật toán này.

## Fixture và kiểm định

Giữ tám người, tám cạnh của Kahn:

- P08, 4 đời, ANCESTORS: đủ tám người; P05 có 1,2; P01/P02 có 2,3.
- P01, 4 đời, DESCENDANTS: P01/P05/P07/P08; P08 có −2,−3.
- P08, 2 đời, ANCESTORS: P05/P07/P08, chỉ hai cạnh trực tiếp.
- P05, 3 đời, BOTH: P01/P02/P05/P07/P08; P08 có −1,−2; P06 không thuộc kết quả.

`verify-topo-dp.cjs` đối chiếu với phép liệt kê đường độc lập, kiểm tra dữ liệu đã đủ tại mỗi VISIT, thứ tự topo khác hợp lệ, mọi snapshot, hai chiều animation, Pause, đổi query và rời slide. Render ba viewport 1920×1080, 1440×900, 1366×768. `verify-family-view.cjs` tiếp tục kiểm tra Labeler và autoplay.

Nguồn chỉnh: family-slides.cjs, family-view-data.js, family-view-section.js, styles/family-view.css và author-kahn.cjs. Build từ nguồn/manifest; giữ các ID cũ và bổ sung family-dp-order. Các kết quả QA là kiểm định HTML/mô phỏng, không phải chạy Java.
