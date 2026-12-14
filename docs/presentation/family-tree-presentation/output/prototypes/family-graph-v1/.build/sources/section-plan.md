# Section Plan sửa đổi — Records → Graph Modeling → Truy vấn gia phả

## 1. Bài toán trung tâm và Motivation

**Trọng tâm của phần này là chuyển các bản ghi người và quan hệ cha/mẹ–con thành mô hình đồ thị có hướng, rồi tổ chức việc truy xuất trên mô hình đó.** Xây dựng gia phả và tìm tổ tiên chung là hai ứng dụng giúp người nghe thấy ý nghĩa của việc mô hình hóa.

Điểm cần sửa trong narrative trước: câu hỏi E–D đã trở thành trung tâm quá sớm. Bản mới dùng câu hỏi đó để làm lộ nhu cầu truy xuất, sau khi xác lập dữ liệu records đang chứa gì.

### Motivation cần thiết lập

Các bản ghi ban đầu đã biểu diễn được:

- Những người được ghi nhận và thuộc tính của họ.
- ID để nhận diện và nối đúng người giữa các bản ghi.
- Từng quan hệ cha/mẹ–con trực tiếp.

Khi cần tìm quan hệ qua nhiều thế hệ, xuất hiện một công việc tính toán khác với đọc một bản ghi: **nối các quan hệ theo đúng người và đúng chiều, tiếp tục qua trung gian, giới hạn phạm vi và giữ lại bằng chứng**.

Records vẫn có thể được truy xuất bằng quét, tra cứu hoặc nối dữ liệu. Graph cung cấp một mô hình thống nhất để diễn đạt những phép truy xuất này bằng đỉnh, cạnh và đường đi. Adjacency list cùng chỉ mục ngược là các lựa chọn tổ chức truy cập, không phải bằng chứng graph luôn tối ưu hơn mọi cách lưu trữ.

**Thông điệp xuyên suốt đề xuất:**

> Các bản ghi cho biết từng quan hệ trực tiếp; mô hình đồ thị giúp diễn đạt và tổ chức việc truy xuất những quan hệ được tạo thành từ chúng.

## 2. Ví dụ xuyên suốt và tình huống mở đầu

### Dữ liệu giả định

Một tập ghi chép gia đình gồm sáu người có ID A–F và năm quan hệ:

| Cha/mẹ | Con |
|---|---|
| A | C |
| B | C |
| A | D |
| B | D |
| C | E |

F có trong danh sách người nhưng chưa có quan hệ được ghi nhận.

Ở bước mở đầu, trình bày đây là **hai tập bản ghi liên kết bằng ID**. Chưa dùng ký hiệu \(G=(V,E)\), chưa yêu cầu người nghe nhìn một graph hoàn chỉnh.

Tên và giới tính là thuộc tính người; node dùng ID. Không dùng tên để thay thế định danh hoặc màu để mã hóa giới tính.

### Tình huống dẫn đến nhu cầu truy xuất

**Tình huống minh họa giả định:** người phụ trách ghi chép muốn dựng nhánh tổ tiên của E đến ông/bà, sau đó kiểm tra E và D có tổ tiên chung trong phạm vi được quy định hay không.

Đặt lần lượt các câu hỏi:

1. Bản ghi nào cho biết cha/mẹ trực tiếp của E?
2. Biết C rồi, cần tra cứu tiếp điều gì để tìm thế hệ trước?
3. Có bản ghi nào trực tiếp chứa câu trả lời đầy đủ về tổ tiên của E không?
4. Khi đọc tiếp qua A và B, làm sao giữ đúng người, chiều quan hệ và phạm vi?
5. Có thể tái sử dụng cách nối quan hệ đó khi xét thêm D không?

Người nghe cần nhận ra: **không cần bịa thêm quan hệ; cần tổ chức cách kết hợp các quan hệ đã có**.

### Kết quả minh họa dự kiến

| Ứng dụng | Kết quả theo contract |
|---|---|
| Gia phả tổ tiên của E, ba đời tính cả E | Người: E, C, A, B. Cạnh: C→E, A→C, B→C. D và F không thuộc phạm vi này. |
| Tổ tiên chung của E và D trong phạm vi ba đời | A và B; bằng chứng đi lên: E→C→A, D→A, E→C→B, D→B. |

Các chuỗi đi lên được ghi rõ là **đường truy xuất tổ tiên**. Cạnh dữ liệu vẫn giữ chiều cha/mẹ→con.

Kết quả trên là suy luận minh họa theo contract, chưa phải output thực thi.

## 3. Narrative flow và đề xuất phân chia slide

Đề xuất **9 slide theo nhiệm vụ nhận thức**. Không giữ cấu trúc chín slide trước chỉ vì trùng số lượng; vai trò và thứ tự được tổ chức lại quanh quá trình records→graph.

| Bước/slide | Nhiệm vụ nhận thức và câu hỏi | Visual và phân công slide–speech | Cơ sở đã thiết lập → điều chuẩn bị tiếp |
|---|---|---|---|
| **1. Bản ghi người và quan hệ** | Nhìn rõ dữ liệu đang biết: một bản ghi khẳng định được điều gì? | Hai bảng gọn: người và quan hệ. Đánh dấu một ID xuất hiện ở cả hai bảng. Lời nói giải thích cách ID nối đúng người; chưa giới thiệu chức năng hệ thống thành danh sách. | Các sự kiện trực tiếp → nhu cầu hỏi vượt khỏi một bản ghi. |
| **2. Truy xuất qua người trung gian** | Muốn tìm đến ông/bà của E, phải làm thêm việc gì? | Trên chính bảng quan hệ, lần lượt chỉ bản ghi C–E rồi A–C/B–C; ghi lại các liên hệ vừa nối bằng lời quan hệ ngắn. Lời nói giải thích việc tiếp tục tra cứu và giữ phạm vi. Đây là minh họa suy luận, không phải trace thuật toán. | Các bản ghi có thể nối qua ID → cần mô hình mô tả thống nhất chuỗi quan hệ. |
| **3. Mô hình đồ thị có hướng** | Cách biểu diễn nào làm rõ người, quan hệ và việc nối qua trung gian? | Ánh xạ từng bản ghi sang graph: người→circle có ID; quan hệ→cạnh p→c. Sau trực giác mới chốt \(G=(V,E)\). Lời nói phân biệt thuộc tính người với cấu trúc quan hệ. | Nhu cầu nối quan hệ → đỉnh, cạnh, đường đi có hướng. |
| **4. Các truy vấn trên cùng mô hình** | Cùng graph hỗ trợ dựng gia phả và tìm tổ tiên chung như thế nào? | Giữ graph làm điểm neo; bảng đối chiếu hai query, phạm vi và dạng kết quả. Chỉ rõ các tập người/quan hệ liên quan bằng nhãn và highlight có nghĩa. Lời nói giải thích việc chọn phần graph và tìm các nhánh cùng đi lên tổ tiên; không giải thích thuật toán. | Đã hiểu mô hình → thấy các thao tác truy vấn có chung nền tảng nhưng khác mục tiêu và output. |
| **5. Chu trình làm sai nghĩa tổ tiên** | Graph nào cũng mô tả được gia phả hợp lệ sao? | Biến thể thêm E→A; theo đường A→C→E→A rồi nêu hệ quả A là tổ tiên của chính mình. Sau đó mới chốt điều kiện DAG. Lời nói giải thích mâu thuẫn về quan hệ, không mô tả thuật toán phát hiện cycle. | Đã hiểu chiều cạnh và truy xuất tổ tiên → cần điều kiện bảo đảm mô hình có nghĩa. |
| **6. DAG không nhất thiết là tree** | Loại chu trình có hướng có buộc cấu trúc thành một cây không? | Trở lại graph gốc; làm rõ hai phụ huynh của C/D, các nhánh và F. Đối chiếu với cây có gốc hướng từ cha xuống con. Lời nói phân biệt vòng khi bỏ hướng với chu trình có hướng. | Điều kiện DAG → giữ được cấu trúc nhiều phụ huynh, nhiều nhánh, không liên thông. |
| **7. Danh sách kề theo chiều đi xuống** | Có mô hình rồi, tổ chức tra cứu quan hệ trực tiếp như thế nào? | Graph cạnh bảng `children`. Minh họa `(A,C)` đưa C vào danh sách của A. Lời nói giải thích đây là cách tổ chức cùng tập cạnh, không phải dữ liệu mới. | Mô hình logic đã rõ → lựa chọn cấu trúc lưu trữ phục vụ truy cập. |
| **8. Chỉ mục ngược để đi lên tổ tiên** | Bảng danh sách con có trực tiếp cho biết cha/mẹ của E không? | Cùng cạnh C→E được đối chiếu với `children[C]` và `parents[E]`. Lời nói giải thích có thể quét records để tìm, hoặc lập chỉ mục theo đầu con để tổ chức sẵn việc tra cứu. | Nhu cầu đi lên đã có từ Motivation → lý do cụ thể để xây chỉ mục ngược. |
| **9. Chi phí lưu trữ và kết luận mô hình hóa** | Thêm các chỉ mục cần bao nhiêu bộ nhớ? | Phép đếm phần quản lý đỉnh và tổng mục láng giềng; kết luận \(O(|V|+|E|)\). Lời nói nối lại hành trình: records vẫn là dữ liệu nền, graph định nghĩa cấu trúc quan hệ, chỉ mục phục vụ truy xuất. | Đã thấy từng cấu trúc lưu → hiểu chi phí và vai trò của lựa chọn biểu diễn. |

### Vì sao thứ tự này phù hợp

- **Records đứng trước Motivation về truy xuất:** người nghe phải biết dữ liệu có gì mới đánh giá được câu hỏi nào cần kết hợp dữ liệu.
- **Motivation đứng trước graph:** đường đi xuất hiện như một cách diễn đạt việc nối quan hệ vừa quan sát.
- **Ứng dụng query đứng sau mô hình:** giúp người nghe thấy mô hình hỗ trợ công việc gì, thay vì coi định nghĩa graph là mục tiêu tự thân.
- **DAG xuất hiện khi cần kiểm tra ý nghĩa:** hình có hướng giúp đọc được quan hệ, nhưng phải tránh những quan hệ tự mâu thuẫn.
- **Lưu trữ xuất hiện sau nhu cầu truy cập:** danh sách kề và chỉ mục ngược được lựa chọn vì hướng truy xuất cụ thể, không phải vì chúng nằm trong danh sách kiến thức phải trình bày.

Không bắt mọi slide lặp lại Question→Explanation→Evidence→Conclusion. Phần mở dùng quan sát và câu hỏi; phần graph dùng ánh xạ; phần DAG dùng phản ví dụ; phần bộ nhớ dùng phép đếm.

## 4. Các nội dung kỹ thuật và giới hạn phải giữ chính xác

### Mô hình logic khác cấu trúc lưu trữ

Cần phân biệt rõ:

| Lớp | Ý nghĩa |
|---|---|
| Records | Danh sách người, thuộc tính và quan hệ trực tiếp. |
| Graph có hướng | Cách hiểu toán học: mỗi người là một đỉnh; mỗi quan hệ cha/mẹ–con là một cạnh có hướng. |
| Adjacency list/chỉ mục | Cách tổ chức quan hệ để lấy danh sách con hoặc cha/mẹ. |
| Query | Công việc thực hiện trên mô hình trong một phạm vi xác định. |

“Mô hình hóa records thành graph” không có nghĩa bắt buộc bỏ các bản ghi và thay bằng một định dạng hoàn toàn khác.

Source hiện tại thể hiện chính sự phân biệt này: `FamilyGraph` chứa danh sách người và cạnh; `FamilyTreeBuilder` dựng hai chỉ mục khi xử lý.

:codex-file-citation{path="C:\Users\Cuong\Desktop\DSA\DSA-project\src\main\java\com\familygraph\model\graph\FamilyGraph.java" purpose="source"}

:codex-file-citation{path="C:\Users\Cuong\Desktop\DSA\DSA-project\src\main\java\com\familygraph\familytree\FamilyTreeBuilder.java" purpose="source"}

### Danh sách kề của ví dụ

| ID | `children` | `parents` |
|---|---|---|
| A | C, D | ∅ |
| B | C, D | ∅ |
| C | E | A, B |
| D | ∅ | A, B |
| E | ∅ | C |
| F | ∅ | ∅ |

Bảng dùng ID để giải thích; implementation của builder lưu edge object trong danh sách.

Với \(n=|V|\), \(m=|E|\):

- Phần quản lý các đỉnh/danh sách: \(O(n)\).
- Tổng mục láng giềng trong một chỉ mục: \(O(m)\).
- Hai chỉ mục chỉ tăng hằng số, vẫn \(O(n+m)\), với giả định ID/tham chiếu có kích thước hằng số.

Không khẳng định tìm toàn bộ tổ tiên là \(O(1)\), hoặc \(O(n+m)\) là bộ nhớ của mọi thuật toán và mọi thuộc tính người.

### DAG và tree

- Chu trình phải xét theo **hướng cạnh**.
- Vòng A–C–B–D–A khi bỏ hướng không làm graph gốc thành invalid.
- So sánh tree theo quy ước cây có gốc, cạnh hướng ra từ gốc; C/D có hai phụ huynh và F không liên thông cho thấy không thể mặc định mô hình ấy.
- DAG là điều kiện cần, không thay thế những quy tắc hợp lệ khác.

### Phạm vi kết luận về quan hệ

Theo contract, truy vấn kiểm tra tổ tiên chung trong phạm vi ba đời của project; output có các đường chứng minh.

:codex-file-citation{path="C:\Users\Cuong\Desktop\DSA\DSA-project\docs\contracts\model-contract.md" purpose="source"}

Trình bày kết luận là:

> “Tìm thấy/không tìm thấy tổ tiên chung trong dữ liệu và phạm vi truy vấn.”

Không chuyển thành kết luận cận huyết theo pháp luật, chẩn đoán y khoa hoặc tỷ lệ di truyền. Không tìm thấy trong phạm vi cũng không chứng minh hai người hoàn toàn không có quan hệ ngoài phạm vi hoặc trong dữ liệu chưa ghi nhận.

### Ràng buộc visual

- Circle native mang ID, connector native đúng chiều; không rasterize graph.
- Neutral mặc định; semantic highlight có ý nghĩa và nhãn đi kèm.
- Giữ vị trí node khi chỉ đổi phần đang xét.
- Bước records→graph giữ ánh xạ từng người và từng quan hệ; không bỏ cạnh để hình đẹp.
- Phản ví dụ E→A được đánh dấu riêng, không lẫn vào dữ liệu gốc.
- Slide giữ thông tin cần đối chiếu; lời nói giải thích lý do và cách đọc.
- Chưa cần pseudocode, trace xử lý query hoặc animation.

## 5. Tiêu chí review và quyết định cần duyệt

### Tiêu chí chấp nhận

1. Người nghe giải thích được records đã chứa gì và vì sao query nhiều thế hệ đòi hỏi nối nhiều quan hệ.
2. Mô hình graph xuất hiện sau nhu cầu, không xuất hiện như lựa chọn hiển nhiên chưa được giải thích.
3. Hai ứng dụng query được hiểu như thao tác trên cùng mô hình.
4. Người nghe phân biệt được graph logic với adjacency list và chỉ mục ngược.
5. Ví dụ giữ nguyên sáu người, năm cạnh; chỉ biến thể lỗi có E→A.
6. Đủ định nghĩa \(G=(V,E)\), ID node, chiều cạnh, DAG/tree, danh sách kề hai chiều và lập luận bộ nhớ.
7. Không có tuyên bố records không thể truy xuất, graph luôn tối ưu hoặc query cho kết luận pháp lý/y khoa.
8. Trước mỗi khái niệm mới, trả lời được câu hỏi của NARR-12: **“Tại sao cần tìm hiểu điều này ngay lúc này?”**

### Quyết định đề xuất

- Duyệt **records→nhu cầu truy xuất→graph→ứng dụng** làm trục narrative.
- Giữ fixture sáu người, năm cạnh; dùng E làm điểm xuất phát truy xuất và E–D để minh họa tổ tiên chung.
- Duyệt phương án **9 slide theo nhiệm vụ nhận thức**, không thêm slide Motivation hay slide chuyển tiếp riêng.
- Giữ giới hạn ở mô hình và biểu diễn; chưa triển khai thuật toán query chi tiết.

Bản này thay thế Section Plan trước. Chưa sửa file, tạo Slide Specs hoặc PowerPoint.

**Dừng tại Section Plan Review Gate.**
