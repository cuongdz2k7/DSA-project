# Báo cáo kỹ thuật ứng dụng đồ thị vào bài toán gia phả

Báo cáo mô tả mô hình dữ liệu gia phả, hai truy vấn của dự án và các thuật toán xử lý. Mỗi phần trình bày đầu vào, đầu ra, nguyên lý, quy trình và độ phức tạp.

## Tổng quan bài toán và mô hình dữ liệu

### Bài toán đặt ra

Trong thực tế, dữ liệu gia phả thường xuyên được cập nhật khi có thêm thành viên mới hoặc bổ sung thông tin về các thành viên hiện có.

Nếu lưu trữ trực tiếp tất cả các quan hệ họ hàng như ông bà, anh chị em, cô dì, chú bác,... thì mỗi khi dữ liệu thay đổi, nhiều mối quan hệ liên quan cũng phải được cập nhật theo. Điều này làm tăng khối lượng dữ liệu lưu trữ và gây khó khăn trong việc duy trì tính nhất quán.

Thay vào đó, cơ sở dữ liệu chỉ lưu trữ các **quan hệ cha mẹ – con trực tiếp**, còn các quan hệ gián tiếp sẽ được **xác định thông qua thuật toán** khi có yêu cầu truy vấn.

Tuy nhiên, cách lưu trữ này đặt ra một số vấn đề:

- Làm thế nào để tìm được toàn bộ tổ tiên hoặc hậu duệ của một người khi dữ liệu chỉ ghi nhận quan hệ giữa hai thế hệ liên tiếp?
- Làm thế nào để xác định quan hệ huyết thống giữa hai người khi họ thuộc các nhánh gia đình khác nhau?
- Làm thế nào để truy vết và giải thích kết quả, đồng thời xử lý hiệu quả khi số lượng thành viên ngày càng lớn?

Để giải quyết những vấn đề trên, nhóm sử dụng **đồ thị có hướng để biểu diễn dữ liệu gia phả**, kết hợp với các thuật toán trên đồ thị nhằm giải quyết hai bài toán chính:

- **Dựng gia phả:** Xác định tổ tiên, hậu duệ hoặc cả hai của một người trong phạm vi số đời được yêu cầu.
- **Kiểm tra hôn nhân cận huyết:** Kiểm tra quan hệ huyết thống trực hệ và quan hệ họ hàng trong phạm vi ba đời giữa hai người, đồng thời truy vết các mối quan hệ huyết thống làm căn cứ giải thích kết quả.

### Biểu diễn gia phả bằng đồ thị có hướng

#### Dữ liệu đầu vào

- **Danh sách thành viên:** Mỗi người có một ID duy nhất, tên và giới tính (`MALE`, `FEMALE` hoặc `UNKNOWN`). Giới tính được sử dụng để xác định tên gọi của các quan hệ họ hàng.
- **Danh sách quan hệ:** Mỗi bản ghi biểu diễn một quan hệ cha mẹ – con trực tiếp. Các quan hệ chưa được ghi nhận được xem là dữ liệu chưa đầy đủ.
- **Danh sách truy vấn:** Xác định loại truy vấn, đối tượng cần xét và phạm vi thế hệ.

#### Mô hình hóa đồ thị

Gia phả được biểu diễn dưới dạng đồ thị có hướng G=(V,E), trong đó:

- V: Tập các đỉnh, mỗi đỉnh đại diện cho một người.
- E: Tập các cạnh có hướng, mỗi cạnh biểu diễn quan hệ từ cha hoặc mẹ đến con.

Gọi Parents(c) là tập cha mẹ trực tiếp đã được ghi nhận của người c. Khi đó:

$$
(p,c)\in E \iff p\in\operatorname{Parents}(c)
$$

[Hình minh họa gia phả](https://chatgpt.com/library?file_id=libfile_cfdb3f981a208191a92a84f6ebfb1638&account_id=personal)

Tùy thuộc vào mục đích truy vấn, chương trình có thể duyệt đồ thị theo hai hướng:

- **Tìm hậu duệ:** Duyệt xuôi chiều cạnh, từ cha mẹ đến con.
- **Tìm tổ tiên:** Duyệt ngược chiều cạnh, từ con đến cha mẹ.

### Truy vấn dựng gia phả theo số đời

Truy vấn `FAMILY_TREE` nhận người trung tâm t, số đời nguyên k ≥ 1 và hướng tra cứu. Với mỗi người v, nhóm xét hai tập mức:

$$
\begin{aligned}
L_{\mathrm{anc}}(v) &= \bigl\{\,\lvert P\rvert : P\in\mathcal{P}_{k-1}(v,t)\,\bigr\},\\
L_{\mathrm{desc}}(v) &= \bigl\{\,-\lvert P\rvert : P\in\mathcal{P}_{k-1}(t,v)\,\bigr\}.
\end{aligned}
$$

trong đó độ dài của đường P được tính bằng số cạnh. Mức dương biểu thị tổ tiên, mức âm biểu thị hậu duệ và mức 0 biểu thị người trung tâm. Ví dụ, mức +1 là cha hoặc mẹ, mức +2 là ông hoặc bà, còn mức -1 là con.

| Hướng truy vấn | Cách chọn quan hệ với t |
|---|---|
| `ANCESTORS` | Dùng tập mức tổ tiên của v, tức tìm các đường từ v đi xuống t. Khi tra cứu từ t, ta lần ngược theo các cạnh cha mẹ. |
| `DESCENDANTS` | Dùng tập mức hậu duệ của v, tức tìm các đường từ t đi xuống v. |
| `BOTH` | Hợp hai tập mức thu được khi xét tổ tiên và hậu duệ độc lập từ t. |

Cách tách hai hướng giúp xác định chính xác phạm vi của `BOTH`. Ví dụ, từ t có thể đi ngược lên cha mẹ rồi đi xuôi xuống anh chị em của t. Đường đó đổi chiều giữa chừng, nên không tạo ra quan hệ tổ tiên hay hậu duệ của t trong truy vấn này.

**Kết quả** gồm những người có tập mức khác rỗng, các nhãn tương ứng với từng mức và những cạnh thực sự nằm trên đường hợp lệ. Nếu cùng một người có cả đường dài một cạnh và hai cạnh tới t, kết quả giữ cả mức +1 và +2 dưới cùng một ID. Ngược lại, nhiều đường có cùng độ dài chỉ tạo một mức, nhưng các cạnh của từng đường vẫn được giữ để dựng sơ đồ. Do đó, một cạnh nối hai người xuất hiện trong kết quả chỉ được đưa vào sơ đồ khi nó thuộc ít nhất một đường trong phạm vi truy vấn.

### Truy vấn tìm tổ tiên chung trong ba đời

Truy vấn `CHECK_RELATIONSHIP` nhận hai người có ID khác nhau, ký hiệu s₁ và s₂. Với mỗi nguồn s, nhóm tìm những người có thể tới được bằng cách lần ngược tối đa hai cạnh. Viết theo chiều lưu của đồ thị, tập này là:

$$
A_2(s)=\{\,a\in V \mid \mathcal{P}_2(a,s)\ne\varnothing\,\}.
$$

Nguồn s thuộc A₂(s) nhờ đường dài 0 cạnh. Quy ước này bao quát cả quan hệ trực hệ. Chẳng hạn nếu s₁ là ông của s₂, s₁ có thể xuất hiện trong cả hai tập. Tập tổ tiên chung được xác định bằng giao:

$$
C=A_2(s_1)\cap A_2(s_2).
$$

Với mỗi a thuộc C, hệ thống trả **mọi đường hợp lệ** từ từng nguồn lên a. Mỗi đường được trình bày theo trình tự người nguồn → cha mẹ → tổ tiên. Tập người và cạnh xuất hiện trên các đường này tạo thành sơ đồ bằng chứng. Các cạnh trên sơ đồ vẫn mang chiều cha mẹ → con như trong dữ liệu gốc.

Truy vấn này minh họa cách hỗ trợ tra cứu quan hệ huyết thống trước hôn nhân. Nếu C rỗng, chương trình kết luận rằng **chưa tìm thấy tổ tiên chung trong phạm vi ba đời trên dữ liệu đã cung cấp**. Dữ liệu có thể thiếu một nhánh hoặc tổ tiên chung có thể nằm xa hơn giới hạn truy vấn.

### Ví dụ nối hai truy vấn trên cùng một đồ thị

Xét dữ liệu thu gọn dưới đây. Mỗi ô ở cột phải liệt kê các cha hoặc mẹ đã được ghi nhận. Ví dụ, hàng P05 tương ứng với hai cạnh P03 → P05 và P02 → P05.

| Người | Cha mẹ được ghi nhận |
|---|---|
| P01, P02 | Chưa có dữ liệu |
| P03 | P01 và P02 |
| P04 | P01 và P02 |
| P05 | P03 và P02 |
| P06 | P04 |

**Dựng gia phả tổ tiên của P05 trong ba đời.** Người P02 xuất hiện ở mức +1 qua cạnh trực tiếp P02 → P05, đồng thời ở mức +2 qua đường P02 → P03 → P05. Kết quả ghi một người P02 với hai mức quan hệ.

**Tìm tổ tiên chung của P05 và P06 trong ba đời.** Lần ngược tối đa hai cạnh từ mỗi người cho hai tập sau.

$$
\begin{aligned}
A_2(\mathrm{P05}) &= \{\mathrm{P05},\mathrm{P03},\mathrm{P02},\mathrm{P01}\},\\
A_2(\mathrm{P06}) &= \{\mathrm{P06},\mathrm{P04},\mathrm{P01},\mathrm{P02}\}.
\end{aligned}
$$

$$
A_2(\mathrm{P05})\cap A_2(\mathrm{P06}) = \{\mathrm{P01},\mathrm{P02}\}.
$$

Riêng với tổ tiên chung P02, có hai đường từ P05 và một đường từ P06. Ba đường đều được giữ làm bằng chứng.

Ví dụ này cho thấy hai đầu ra cần lưu thông tin ở mức khác nhau. Khi dựng gia phả, **tập mức** cho biết một người ở những vị trí thế hệ nào so với người trung tâm. Khi tìm tổ tiên chung, **từng đường đi** cho phép người đọc kiểm tra các quan hệ trực tiếp đã dẫn đến kết quả.

## Quy ước phân tích

- Trong biểu thức độ phức tạp, V và E lần lượt là số người và số cạnh. S là số ký tự văn bản đầu vào. Chi phí tra cứu bằng bảng băm được tính theo kỳ vọng hằng số, với ID có độ dài bị chặn.
- Hai chỉ mục `children` và `parents` đều được lập từ cùng danh sách cạnh. Việc lập chỉ mục tốn **Θ(V + E)** thời gian và không gian. Các mục bên dưới ghi rõ lúc nào chi phí này đã được tính.

## 1. Kiểm tra đầu vào và phát hiện chu trình bằng DFS

### 1.1. Bài toán, đầu vào và đầu ra

- **Đầu vào.** Văn bản gồm `PERSON_COUNT`, các dòng `PERSON`, `EDGE_COUNT`, các dòng `EDGE` và đúng một dòng `QUERY` ở cuối. Sau khi đọc thành công, bộ phát hiện chu trình nhận các ID cùng cạnh có hướng đã qua kiểm tra về số lượng, ID và cạnh.
- **Đầu ra của quy trình.** Hoặc dữ liệu chuẩn hóa gồm danh sách người, cạnh và query, hoặc lỗi đầu tiên theo thứ tự kiểm tra. Lỗi `DIRECTED_CYCLE` kèm dãy ID khép kín, với ID đầu lặp lại ở cuối.
- **Đầu ra của DFS.** Một chu trình cụ thể nếu phát hiện cạnh quay lại đường DFS đang hoạt động, hoặc danh sách rỗng sau khi đã xét toàn bộ đồ thị.

### 1.2. Nguyên lý và tính đúng đắn

DFS phân biệt ba trạng thái để xác định một cạnh có khép chu trình hay chỉ gặp lại một đỉnh đã xử lý.

- **Chưa thăm.** DFS có thể mở rộng sang đỉnh này.
- **Đang thăm.** Đỉnh nằm trên đường DFS hiện tại. Nếu cạnh từ đỉnh đang xét quay về đây, đoạn đường giữa hai đỉnh cùng cạnh quay về tạo thành chu trình.
- **Đã hoàn tất.** DFS đã xét hết các cạnh đi ra khỏi đỉnh. Cạnh tới đỉnh này tự nó chưa đủ để kết luận có chu trình.

DFS lưu đường đang thăm và vị trí của từng đỉnh trên đường đó để trả lại chính xác đoạn khép kín.

### 1.3. Quy trình thực hiện

#### Đọc, kiểm tra và chuẩn hóa dữ liệu

1. **Đọc cú pháp.** Xác định các khối bản ghi người, cạnh và truy vấn theo các dòng đánh dấu. Giữ riêng số lượng khai báo và số bản ghi đọc được để đối chiếu ở bước tiếp theo.

2. **Kiểm tra bản ghi và tham chiếu.** Thực hiện các kiểm tra theo thứ tự ưu tiên sau.
   - Đối chiếu số lượng khai báo với số bản ghi thực tế.
   - Kiểm tra ID duy nhất và giá trị giới tính hợp lệ.
   - Kiểm tra mọi ID được dùng trong cạnh và truy vấn đều đã được khai báo.
   - Từ chối cạnh trùng và cạnh có cùng người ở hai đầu.

3. **Kiểm tra đồ thị và truy vấn.** Sau khi mọi cạnh đã có hai đầu hợp lệ, dùng DFS để phát hiện chu trình. Nếu đồ thị không có chu trình, tiếp tục kiểm tra quy tắc giới tính của phụ huynh và các tham số của truy vấn.

4. **Chuẩn hóa hoặc trả lỗi.** Trả lỗi đầu tiên nếu một kiểm tra thất bại. Khi toàn bộ dữ liệu hợp lệ, chuyển các trường về kiểu phù hợp, chẳng hạn chuyển số đời từ văn bản thành số nguyên.

#### Các bước DFS

1. **Chọn điểm bắt đầu.** Ban đầu, mọi đỉnh đều chưa thăm. Chọn đỉnh chưa thăm đầu tiên, đánh dấu đang thăm và đưa vào cuối đường DFS hiện tại.
2. **Xét từng cạnh u → v.**
   - Nếu v **chưa thăm**, tiếp tục DFS từ v. Khi nhánh đó hoàn tất, quay về u và xét cạnh kế tiếp.
   - Nếu v **đang thăm**, v đã nằm trên đường hiện tại. Lấy đoạn từ v đến u rồi thêm v vào cuối để khép chu trình. Trả chu trình ngay.
   - Nếu v **đã hoàn tất**, tiếp tục xét cạnh kế tiếp của u.
3. **Quay lui.** Sau khi xét hết các cạnh đi ra từ u, lấy u khỏi đường hiện tại và đánh dấu đã hoàn tất.
4. **Duyệt hết đồ thị.** Khi một nhánh kết thúc, tiếp tục từ đỉnh chưa thăm khác. Nếu đã xét hết đồ thị mà chưa gặp cạnh quay lại đường đang thăm, kết luận không có chu trình.

### 1.4. Sơ đồ và kết quả

```mermaid
flowchart LR
    A --> B
    A --> C
    A --> D
    B --> E
    C --> B
    C --> I
    E --> H
    D --> F
    F --> E
    F --> G
    G --> D
    classDef cycle fill:#fee2e2,stroke:#b91c1c,color:#111827
    class D,F,G cycle
    linkStyle 7,9,10 stroke:#b91c1c,stroke-width:3px
```

**Hình 1. Chu trình trong đồ thị đầu vào.** Các cạnh tô đỏ khép vòng qua D, F và G. Cạnh G → D quay về đỉnh D đang nằm trên đường DFS nên cung cấp bằng chứng về chu trình.

#### Kết quả trên dữ liệu mẫu

| Tình huống | Kết quả |
|---|---|
| Dữ liệu gia phả mẫu hợp lệ | Truy vấn tổ tiên của P03 trong 2 đời |
| Thay cạnh P01 → P03 bằng P99 → P03 | Báo lỗi ID P99 chưa được khai báo |
| Đồ thị DFS có cạnh G → D | Phát hiện chu trình D → F → G → D |
| Bỏ cạnh G → D | DFS hoàn tất và không phát hiện chu trình |

### 1.5. Độ phức tạp

#### Thời gian

- **DFS khi đồ thị là DAG hoặc chu trình được phát hiện muộn:** Θ(V + E). Thuật toán khởi tạo trạng thái cho `V` đỉnh, thăm mỗi đỉnh tối đa một lần và xét mỗi cạnh tối đa một lần. Việc cắt đường hoạt động để trả chu trình tốn thêm tối đa O(V).
- **DFS phát hiện sớm:** Với danh sách kề có sẵn, số cạnh thực sự xét có thể rất nhỏ. Nếu khởi tạo trạng thái cho toàn bộ đỉnh, bước này vẫn tốn Θ(V) để khởi tạo trạng thái. Nếu tính cả dựng danh sách kề, chi phí chuẩn bị là Θ(V + E).
- **Toàn bộ quy trình đầu vào.** Dữ liệu đúng cú pháp và phải đi qua các bước kiểm tra đồ thị có chi phí kỳ vọng Θ(S + V + E). Một lỗi cú pháp có thể dừng trước khi tạo đồ thị. Bước đọc cú pháp vẫn cần tách văn bản thành các dòng trước khi kiểm tra cấu trúc. Trường hợp trung bình phụ thuộc vị trí lỗi và cấu trúc đồ thị.

#### Không gian

- **Danh sách kề.** Chiếm Θ(V + E) bộ nhớ.
- **Bộ nhớ phụ của DFS.** Trạng thái đỉnh, đường đang thăm, bảng vị trí và ngăn xếp đệ quy chiếm O(V). Một chuỗi dài có thể làm độ sâu đệ quy đạt Θ(V).
- **Toàn bộ quy trình đầu vào.** Bao gồm cả văn bản và bản ghi, tổng bộ nhớ là O(S + V + E).

## 2. Sắp xếp topo bằng thuật toán Kahn

### 2.1. Bài toán, đầu vào và đầu ra

- **Đầu vào.** Đồ thị gia phả hợp lệ và danh sách người theo thứ tự xuất hiện trong đầu vào.
- **Đầu ra.** Một thứ tự chứa mỗi ID đúng một lần. Với mọi cạnh cha mẹ → con, ID phụ huynh xuất hiện trước ID người con.
- **Vai trò.** Thứ tự này xác định thứ tự xử lý các phụ thuộc của DP. Tầng gia phả cuối cùng còn phụ thuộc người trung tâm, hướng và số đời trong truy vấn.

### 2.2. Nguyên lý và tính đúng đắn

- **Điều kiện chọn đỉnh.** Bậc vào còn lại của một người đếm số phụ huynh chưa xuất hiện trong kết quả. Khi bậc vào này bằng 0, người đó có thể được thêm vào thứ tự topo.
- **Thứ tự xử lý.** Hàng đợi FIFO lấy người đủ điều kiện theo thứ tự họ được đưa vào hàng đợi. Khi một phụ huynh được xử lý, mỗi cạnh đi ra làm giảm bậc vào còn lại của người con tương ứng.
- **Tính đúng đắn.** Tại thời điểm một người được lấy ra, mọi phụ huynh của họ đã đứng trước trong kết quả. Mỗi DAG hữu hạn còn đỉnh luôn có ít nhất một đỉnh bậc vào bằng 0 trong phần chưa xử lý, nên thuật toán có thể tiếp tục đến khi đưa hết mọi người vào kết quả.

### 2.3. Quy trình thực hiện

1. **Tính bậc vào ban đầu.** Với mỗi cạnh p → c, cộng một vào bậc vào của c. Đồng thời giữ danh sách con của mỗi người để biết những đỉnh cần cập nhật khi xử lý họ.

2. **Khởi tạo hàng đợi.** Đưa những người có bậc vào bằng 0 vào hàng đợi theo thứ tự đầu vào. Họ đã đủ điều kiện được đặt vào kết quả.

3. **Lấy một người và cập nhật các con.** Lấy người ở đầu hàng đợi, thêm ID của họ vào cuối thứ tự topo rồi giảm bậc vào của mỗi người con đi một. Nếu mức đếm vừa về 0, thêm người con vào cuối hàng đợi.

4. **Kết thúc khi hàng đợi rỗng.** Với DAG hợp lệ, kết quả chứa đủ mọi ID. Nếu vẫn còn người chưa được đưa vào kết quả, phần đồ thị còn lại có chu trình.

### 2.4. Sơ đồ và kết quả

```mermaid
flowchart TD
    P01 --> P05
    P02 --> P05
    P03 --> P06
    P04 --> P06
    P05 --> P07
    P06 --> P07
    P05 --> P08
    P07 --> P08
```

**Hình 2. Đồ thị dùng để sắp xếp topo.** P07 chỉ được đưa vào hàng đợi sau khi cả P05 và P06 được xử lý, vì hai người này đều có cạnh đi vào P07.

#### Kết quả trên dữ liệu mẫu

Thứ tự topo thu được là **P01, P02, P03, P04, P05, P06, P07, P08**. Mỗi ID xuất hiện đúng một lần và phụ huynh luôn đứng trước người con của mình.

### 2.5. Độ phức tạp

#### Thời gian

**Θ(V + E)** cho mọi DAG khi xây dựng chỉ mục và xử lý toàn bộ đồ thị. Việc lập chỉ mục quét mọi người và cạnh. Trong quá trình chạy, mỗi người vào và ra hàng đợi đúng một lần, mỗi cạnh đi ra làm giảm đúng một bậc vào. Một đồ thị rời rạc có thể có hàng đợi rộng và một chuỗi có hàng đợi hẹp, nhưng cả hai đều cần xử lý toàn bộ đầu vào. Với `V, E` đã cố định, trường hợp tốt, trung bình và xấu có cùng bậc tăng trưởng.

#### Không gian

- **Chỉ mục kề.** Chiếm Θ(V + E) bộ nhớ.
- **Bộ nhớ phụ của Kahn.** Bảng bậc vào, hàng đợi và thứ tự kết quả chiếm O(V). Hàng đợi có thể đồng thời chứa Θ(V) đỉnh nếu nhiều đỉnh có bậc vào bằng 0.

## 3. Dựng gia phả bằng quy hoạch động theo thứ tự topo

### 3.1. Bài toán, đầu vào và đầu ra

- **Đầu vào.** DAG đã qua kiểm tra, một thứ tự topo hợp lệ và truy vấn `(t, k, direction)`.
- **Đầu ra.** Danh sách người được chọn theo thứ tự topo, tập mức thế hệ của từng người, các nhãn được suy ra từ mức và giới tính, cùng các cạnh có tham gia vào truy vấn.
- **Quy ước.** Mức 0 là bản thân, mức dương là tổ tiên, mức âm là hậu duệ. `k = 1` chỉ lấy người trung tâm. Với `BOTH`, thực hiện hai lượt độc lập rồi hợp kết quả. Cách này giữ đúng phạm vi tổ tiên và hậu duệ của người trung tâm.

### 3.2. Nguyên lý và tính đúng đắn

- **Trạng thái.** Mỗi người có một tập mức thế hệ so với người trung tâm. Người trung tâm bắt đầu với mức 0, còn những người khác có tập rỗng.
- **Tìm tổ tiên.** Duyệt theo thứ tự topo ngược. Trên mỗi quan hệ, truyền mức từ người con lên cha mẹ và tăng mức thêm 1.
- **Tìm hậu duệ.** Duyệt theo thứ tự topo thuận. Trên mỗi quan hệ, truyền mức từ cha mẹ xuống con và giảm mức đi 1.
- **Giới hạn và xử lý trùng.** Chỉ truyền mức khi đường đi còn có thể nối thêm một cạnh trong giới hạn truy vấn. Nếu nhiều đường cho cùng một mức, lưu mức đó một lần và giữ các cạnh đã tham gia truyền.
- **Tính đúng đắn.** Theo thứ tự topo của hướng đang xét, mọi đỉnh có thể truyền mức tới một người đều được xử lý trước người đó. Khi đến lượt truyền tiếp, tập mức của người này đã nhận đủ đóng góp từ các nhánh trước.

### 3.3. Quy trình thực hiện

#### Tính tập mức

1. **Xác định giới hạn và hướng.** Với truy vấn k đời, chỉ xét tối đa D=k-1 cạnh. Chọn topo ngược và đi lên cha mẹ khi tìm tổ tiên. Chọn topo thuận và đi xuống con khi tìm hậu duệ.

2. **Khởi tạo riêng cho từng lượt.** Gán tập mức {0} cho người trung tâm t. Mọi người khác bắt đầu với tập rỗng. Với hướng `BOTH`, mỗi lượt có bảng mức riêng.

3. **Truyền từng mức trong biên.** Khi tới một người theo thứ tự đã chọn, xét mỗi mức ℓ của họ. Nếu trị tuyệt đối của ℓ nhỏ hơn D, truyền ℓ+1 lên từng cha mẹ hoặc truyền ℓ-1 xuống từng người con, tùy hướng đang xét. Hợp các giá trị mới vào tập mức người nhận. Nếu trị tuyệt đối của ℓ bằng D, giữ mức ở người hiện tại và dừng mở rộng từ mức đó.

4. **Ghi cạnh đã dùng.** Mỗi cạnh truyền được ít nhất một mức đều được giữ theo chiều cha mẹ → con, kể cả khi đỉnh nhận đã có mức này từ một nhánh khác.

#### Dựng kết quả hiển thị

5. **Hợp và lọc kết quả.** Với `BOTH`, hợp hai tập mức của từng người và hai tập cạnh sau khi cả hai lượt hoàn tất. Lấy những người có tập mức khác rỗng theo thứ tự topo.

6. **Gắn nhãn và chọn tầng.** Dùng dấu, độ lớn của mức và giới tính được ghi nhận để xác định từng nhãn. Mỗi người xuất hiện một lần tại tầng tương ứng với mức xa người trung tâm nhất. Họ vẫn mang đủ mọi nhãn đã tính được.

### 3.4. Sơ đồ và kết quả

```mermaid
flowchart TD
    P01["P01 · +2, +3"] --> P05["P05 · +1, +2"]
    P02["P02 · +2, +3"] --> P05
    P03["P03 · +3"] --> P06["P06 · +2"]
    P04["P04 · +3"] --> P06
    P05 --> P07["P07 · +1"]
    P06 --> P07
    P05 --> P08["P08 · 0"]
    P07 --> P08
    classDef multiple fill:#ede9fe,stroke:#6d28d9,color:#111827
    class P05,P01,P02 multiple
```

**Hình 3. Các mức tổ tiên so với P08 trong bốn đời.** P05 có mức +1 qua cạnh trực tiếp tới P08 và mức +2 qua P07. Một đỉnh P05 mang cả hai mức trên sơ đồ.

#### Kết quả trên dữ liệu mẫu

Kết quả dưới đây ứng với truy vấn tổ tiên của P08 trong bốn đời.

| Người | Tập mức | Nhãn quan hệ | Tầng hiển thị |
|---|---|---|---:|
| P01 | {+2,+3} | Ông, cụ ông | +3 |
| P02 | {+2,+3} | Bà, cụ bà | +3 |
| P03 | {+3} | Cụ ông | +3 |
| P04 | {+3} | Cụ bà | +3 |
| P05 | {+1,+2} | Bố, ông | +2 |
| P06 | {+2} | Bà | +2 |
| P07 | {+1} | Mẹ | +1 |
| P08 | {0} | Bản thân | 0 |

Với truy vấn bốn đời, sơ đồ giữ tám người và tám cạnh. Với truy vấn hai đời, kết quả chỉ giữ P05, P07 và P08 cùng hai cạnh trực tiếp tới P08.

### 3.5. Độ phức tạp

#### Thời gian

Đặt `D = k − 1`. Mỗi người có tối đa `D + 1` mức trong một lượt. Đặt `q_v` là số mức khác nhau được giữ cho người `v` sau khi hợp kết quả. Với tập băm, cận trên của quét đỉnh và truyền mức là **O((V + E)(D + 1))**. Sắp mức để xuất kết quả tốn thêm tối đa **O(Σ q_v log(q_v + 1))**. Nếu cần chạy Kahn trước đó, cộng Θ(V + E).

- **Trường hợp tốt.** Với `k = 1` hoặc vùng truy vấn rất nhỏ, số mức được truyền ít hoặc bằng 0. Quy trình vẫn dựng chỉ mục và quét các danh sách nên chi phí cơ sở của truy vấn là Θ(V + E).
- **Trường hợp có nhiều mức.** Trong DAG có các cạnh đi tắt qua thế hệ, cùng một người có thể nhận nhiều độ dài đường. Nếu các đỉnh mang nhiều mức còn trong biên và có nhiều cạnh để truyền tiếp, mỗi cạnh có thể nhận tới O(D + 1) giá trị. Chi phí thực tế phụ thuộc vào tổng số mức được truyền qua các cạnh và số mức phải sắp ở đầu ra.
- **Trung bình.** Cần phân bố dữ liệu và truy vấn để định lượng. Với số đời được cố định, cận thời gian kể cả chuẩn hóa thứ tự mức là O(V + E).

#### Không gian

- **Cấu trúc đồ thị.** Chỉ mục kề và tập cạnh được chọn chiếm O(V + E).
- **Trạng thái và nhãn.** Mỗi người giữ tối đa D + 1 mức trong mỗi lượt. Bảng mức và các nhãn chiếm O(V(D + 1)).
- **Tổng không gian.** Cận trên, kể cả kết quả, là O(V(D + 1) + E). Hai lượt của hướng BOTH chỉ làm tăng hệ số hằng.

## 4. Kiểm tra tổ tiên chung trong ba đời bằng BFS

### 4.1. Bài toán, đầu vào và đầu ra

- **Đầu vào.** Đồ thị hợp lệ và hai ID khác nhau `s₁`, `s₂`.
- **Đầu ra.** Danh sách ID tổ tiên chung theo thứ tự tăng dần, mọi đường đi hợp lệ từ từng người nguồn đến mỗi tổ tiên chung và tập người/cạnh dùng để vẽ bằng chứng. Trong mỗi nhóm tổ tiên, đường của người nguồn thứ nhất đứng trước đường của người nguồn thứ hai.
- **Phạm vi.** Từ mỗi nguồn xét đường dài 0, 1 hoặc 2 cạnh theo chiều con → cha mẹ. Đường 0 cạnh giúp nhận ra trường hợp một người là cha mẹ hoặc ông bà của người còn lại. Một kết quả rỗng có nghĩa là không tìm thấy tổ tiên chung trong cửa sổ ba đời trên dữ liệu đã cung cấp.

### 4.2. Nguyên lý và tính đúng đắn

- **Đơn vị duyệt.** Mỗi phần tử trong hàng đợi là một đường đi từ người nguồn tới một ID hiện tại. Hai đường khác nhau có thể kết thúc ở cùng một người và đều có giá trị làm bằng chứng.
- **Phạm vi mở rộng.** BFS xử lý theo độ dài không giảm. Một đường được ghi nhận khi lấy khỏi hàng đợi và chỉ được mở rộng nếu có ít hơn hai cạnh.
- **Tính đúng đắn.** Đường ban đầu có 0 cạnh. Mỗi đường hợp lệ dài một hoặc hai cạnh được tạo bằng cách nối một phụ huynh vào tiền tố ngắn hơn. Do mọi tiền tố trong biên đều được xét, hai lượt BFS thu được đầy đủ các đường hợp lệ từ hai người nguồn.
- **Tổng hợp kết quả.** Một ID thuộc giao hai tập đích khi cả hai nguồn đều tới được ID đó trong phạm vi ba đời. Các đường truy ngược được giữ riêng, còn các cạnh trong đồ thị bằng chứng mang chiều cha mẹ đến con như trong dữ liệu ban đầu.

### 4.3. Quy trình thực hiện

#### Tìm các đường từ từng nguồn

1. **Chuẩn bị danh sách phụ huynh.** Từ mỗi cạnh cha mẹ → con, thêm phụ huynh vào danh sách của người con. Nhờ đó, khi đang ở một người, ta có thể tra ngay các bước đi ngược lên trên.

2. **Khởi tạo và lấy đường ra khỏi hàng đợi.** Với nguồn s, đưa đường chỉ chứa s vào hàng đợi. Mỗi khi lấy ra một đường, ghi đường đó vào nhóm của ID đứng cuối. Đường khởi tạo có 0 cạnh nên chính s cũng xuất hiện trong tập kết quả của lượt này.

3. **Mở rộng nếu còn trong biên.** Nếu đường đã có hai cạnh, giữ đường trong nhóm và chuyển sang phần tử tiếp theo. Nếu đường có ít hơn hai cạnh, nối lần lượt từng phụ huynh của đỉnh cuối để tạo các đường mới và đưa vào đuôi hàng đợi. Hai đường tới cùng một ID vẫn được giữ riêng. Tiếp tục đến khi hàng đợi rỗng, rồi thực hiện tương tự cho nguồn còn lại.

#### Lấy giao và gom bằng chứng

4. **Xác định tổ tiên chung.** Lấy giao hai tập ID cuối đường và sắp các ID chung theo thứ tự tăng dần. Với mỗi ID chung, lấy đầy đủ đường từ nguồn thứ nhất, sau đó đến các đường từ nguồn thứ hai.

5. **Dựng đồ thị bằng chứng.** Hợp tất cả người và cạnh xuất hiện trên các đường đã chọn. Một bước đi từ con lên cha hoặc mẹ trong đường được lưu thành cạnh cha mẹ → con trên đồ thị bằng chứng.

### 4.4. Sơ đồ và kết quả

```mermaid
flowchart TD
    P01 --> P03
    P02 --> P03
    P01 --> P04
    P02 --> P04
    P03 --> P05
    P04 --> P06
    P02 --> P05
    classDef common fill:#ede9fe,stroke:#6d28d9,color:#111827
    classDef first fill:#dbeafe,stroke:#1d4ed8,color:#111827
    classDef second fill:#fce7f3,stroke:#be185d,color:#111827
    class P01,P02 common
    class P05 first
    class P06 second
```

**Hình 4. Đồ thị bằng chứng cho truy vấn P05 và P06.** P01 và P02 là hai tổ tiên chung. Cạnh P02 → P05 và nhánh P02 → P03 → P05 tương ứng với hai đường từ P05 tới P02 khi lần ngược.

#### Kết quả trên dữ liệu mẫu

| Tổ tiên chung | Đường từ P05 | Đường từ P06 |
|---|---|---|
| P01 | P05 → P03 → P01 | P06 → P04 → P01 |
| P02 | P05 → P02 và P05 → P03 → P02 | P06 → P04 → P02 |

Kết quả có **hai tổ tiên chung, năm đường đi, sáu người và bảy cạnh bằng chứng**. Với cặp Q09/Q10, giao hai tập tổ tiên rỗng trong phạm vi ba đời. Khi tăng giới hạn lên ba cạnh để đối chứng, giao gồm Q01 và Q02.

### 4.5. Độ phức tạp

#### Thời gian

Với một nguồn `s`, gọi `d⁻(u)` là số cạnh đi vào `u` và `P_s` là số đường được tạo ở độ dài 0–2.

$$
P_s=1+|\operatorname{Parents}(s)|+\sum_{p\in\operatorname{Parents}(s)}d^-(p).
$$

Các cha mẹ trực tiếp của `s` khác nhau do đồ thị không có cạnh trùng. Không có cạnh tự thân, nên mỗi nhóm cạnh đi vào một phụ huynh `p` tách biệt với nhóm cạnh đi vào `s` và các phụ huynh khác. Vì vậy `P_s ≤ 1 + E`. Mỗi đường chứa tối đa ba ID nên mỗi thao tác sao chép và đọc đường có chi phí hằng số theo giới hạn hiện tại.

Gọi `C` là số ID chung. Cài đặt quét `V + E` để lập chỉ mục và lọc bằng chứng theo thứ tự đầu vào. Hai lượt BFS và việc gom đường có tổng chi phí O(1 + E). Lấy giao bằng bảng băm và sắp ID chung cho cận tổng **O(V + E + C log(C + 1))**.

- **Trường hợp tốt.** Khi hai nguồn có ít hoặc không có phụ huynh được ghi nhận, phần BFS rất nhỏ. Cài đặt vẫn quét đầu vào nên tổng thời gian là Θ(V + E).
- **Trường hợp xấu.** Nhiều nhánh trong hai bước làm tăng số đường, đồng thời nhiều tổ tiên chung có thể làm chi phí sắp xếp đáng kể nếu các ID gặp theo thứ tự bất lợi. Giới hạn hai cạnh vẫn áp dụng cho từng đường.
- **Trung bình.** Kích thước vùng tổ tiên, số đường và số ID chung phụ thuộc dữ liệu. Nếu mỗi người có tối đa hai phụ huynh thì một nguồn tạo tối đa `1 + 2 + 4 = 7` đường. Hợp đồng cho phép nhiều phụ huynh có giới tính `UNKNOWN`, nên con số này chỉ dùng khi bổ sung giả định đó.

#### Không gian

- **Chỉ mục phụ huynh.** Chiếm O(V + E), kể cả các danh sách rỗng.
- **Đường đi và bằng chứng.** Nếu hai nguồn sinh P₁ và P₂ đường thì hàng đợi và bảng lưu đường chiếm O(P₁ + P₂), vì mỗi đường có tối đa ba ID. Tập người và cạnh bằng chứng nằm trong cận O(V + E).
- **Tổng không gian.** Với cửa sổ ba đời cố định, tổng bộ nhớ là O(V + E). Nếu tăng giới hạn, chi phí phụ thuộc vào số tiền tố đường và chiều dài của chúng.

## Kết luận và phạm vi triển khai

| Thuật toán | Vai trò trong bài toán | Thời gian | Không gian |
|---|---|---|---|
| DFS ba trạng thái | Phát hiện và trích một chu trình | O(V + E), tính cả chuẩn bị danh sách kề | O(V) phụ trợ cho DFS; O(V + E) nếu tính cả chỉ mục |
| Kahn | Tạo thứ tự cha mẹ trước con | Θ(V + E) | O(V) phụ trợ; O(V + E) nếu tính cả chỉ mục |
| DP theo topo | Tạo tập mức, cạnh kết quả và nhãn gia phả | O((V + E)(D + 1) + Σ q_v log(q_v + 1)) | O(V(D + 1) + E) |
| BFS trên đường đi | Lấy tổ tiên chung và bằng chứng trong ba đời | O(V + E + C log(C + 1)) | O(V + E) |

- **Dựng gia phả.** Báo cáo mô tả phương án DP theo topo trên slide. Mã Java hiện tính mức bằng cách duyệt theo trạng thái gồm ID và mức, sau đó dùng thứ tự topo để sắp kết quả.
- **Tìm tổ tiên chung.** Báo cáo mô tả BFS theo đặc tả. Mã Java hiện có một nhánh trả rỗng khi hai người cùng giới tính, do đó kết quả của nhánh này có thể khác đặc tả.

## Tổ chức buổi trình bày

Thời lượng đề xuất là một tiết, gồm phần mô hình hóa dữ liệu, phân tích bốn thuật toán và giải thích kết quả của hai truy vấn trên dữ liệu mẫu.

## Tài liệu dự án được đối chiếu

- `docs/contracts/model-contract.md` và `docs/contracts/luong-xu-ly-input.md`.
- `docs/reports/00_system_overview.md` đến `docs/reports/04_testing_and_complexity.md`.
- `presentation/docs/input-dfs-implementation.md`, `presentation/docs/family-tree-section.md` và `presentation/docs/bfs-section.md`.
- Deck HTML `presentation/gia-pha`. Phần kiểm tra đầu vào và DFS ở slide 15–25, Kahn ở 26–32, DP dựng gia phả ở 33–40 và BFS tìm tổ tiên chung ở 41–51.
