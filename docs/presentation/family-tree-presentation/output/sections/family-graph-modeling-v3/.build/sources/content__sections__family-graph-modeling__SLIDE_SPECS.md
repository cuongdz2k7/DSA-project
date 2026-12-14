# Slide Specs — Family Graph Modeling v2

G4 đã được người dùng phê duyệt trong cuộc trò chuyện. G5 được ủy quyền tạo Specs và triển khai ngay. Chi tiết hình học/table/graph của từng native object trong SLIDE_SPECS.json; không sửa template/master/layout.

Font: Prata30pt title, Prata20pt heading, Roboto12pt body/table, ID Roboto Bold14pt, Gender Roboto Regular12pt. TITLE_ONLY index4, canvas10×5.625in. Static slides, không animation; nguồn ở notes và footer.

## 01 — FGM-MOT — CONTENT

**Tiêu đề:** Quan hệ gián tiếp cần được kiểm tra
**Phương pháp:** giải thích nhu cầu

- **message:** Quan hệ gián tiếp cần được kiểm tra
- **knowledge:** Một người muốn xem nhánh tổ tiên. Một cặp người cần kiểm tra hôn nhân cận huyết.
- **reasoning:** Ghi chép xác nhận từng quan hệ trực tiếp. Câu trả lời lại phụ thuộc nhiều quan hệ nối tiếp.
- **conclusion:** Cần kết hợp đúng quan hệ, giới hạn phạm vi và giữ căn cứ cho kết luận.

**Text hiển thị:**

Tình huống giả định: dùng ghi chép gia đình để trả lời những câu hỏi qua nhiều thế hệ.

Hai nhu cầu từ cùng dữ liệu gia phả

Một người muốn xem nhánh tổ tiên. Một cặp người cần kiểm tra hôn nhân cận huyết.

Khó khăn nằm ở quan hệ gián tiếp

Ghi chép xác nhận từng quan hệ trực tiếp. Câu trả lời lại phụ thuộc nhiều quan hệ nối tiếp.

Cần kết hợp đúng quan hệ, giới hạn phạm vi và giữ căn cứ cho kết luận.

**Visual:** rule:situation

**Notes bổ sung:** Mở bằng nhu cầu trước ID hoặc graph. Records vẫn có thể truy xuất bằng quét/nối; nhu cầu là tổ chức việc kết hợp quan hệ và phạm vi.

**Coverage:** K01

## 02 — FGM-PROB — CONTENT

**Tiêu đề:** Một mô hình phục vụ hai yêu cầu
**Phương pháp:** phát biểu bài toán

- **message:** Một mô hình phục vụ hai yêu cầu
- **knowledge:** Kiểm tra hôn nhân cận huyết
- **reasoning:** Hai yêu cầu dùng cùng quan hệ, nhưng cần hai dạng kết quả khác nhau.
- **conclusion:** Trước khi chọn mô hình, cần xác định dữ liệu nhận vào và kết quả phải trả.

**Text hiển thị:**

Bài toán: từ records, xây dựng mô hình quan hệ có thể truy xuất theo phạm vi của project.

Xây dựng gia phả

Xác định những người và quan hệ
thuộc nhánh, hướng và số đời yêu cầu.
Kết quả dùng để trình bày gia phả.

Kiểm tra hôn nhân cận huyết

Xét cặp người theo tiêu chí tổ tiên chung
trong ba đời của project. Kết luận cần
các đường quan hệ làm bằng chứng.

Hai yêu cầu dùng cùng quan hệ, nhưng cần hai dạng kết quả khác nhau.

Trước khi chọn mô hình, cần xác định dữ liệu nhận vào và kết quả phải trả.

**Visual:** rule:two_goals

**Notes bổ sung:** Tổ tiên chung là căn cứ kỹ thuật, mục tiêu thứ hai là kiểm tra hôn nhân cận huyết theo tiêu chí người dùng đã chốt.

**Coverage:** K02

## 03 — FGM-INPUT — HYBRID

**Tiêu đề:** Input ghi người và quan hệ trực tiếp
**Phương pháp:** giải thích dữ liệu

- **message:** Input ghi người và quan hệ trực tiếp
- **knowledge:** ID duy nhất nhận diện một người.
- **reasoning:** Cùng ID nối đúng người giữa / bảng người và bảng quan hệ.
- **conclusion:** C là cha/mẹ của E; chưa phải / danh sách toàn bộ tổ tiên E.

**Text hiển thị:**

Dữ liệu giả định A–F được giữ nguyên xuyên suốt phần này.

Người

Quan hệ

ID nối dữ liệu

ID duy nhất nhận diện một người.

Cùng ID nối đúng người giữa
bảng người và bảng quan hệ.

C là cha/mẹ của E; chưa phải
danh sách toàn bộ tổ tiên E.

F có mặt, chưa có quan hệ ghi nhận.

**Visual:** table:persons, table:relations

**Notes bổ sung:** Gender là thuộc tính, không mã hóa bằng màu. UNKNOWN chỉ hiển thị UNK. Không thêm tên hoặc quan hệ.

**Coverage:** K03

## 04 — FGM-OUTPUT — CONTENT

**Tiêu đề:** Output cần kết luận cùng bằng chứng
**Phương pháp:** giải thích contract

- **message:** Output cần kết luận cùng bằng chứng
- **knowledge:** Có tổ tiên chung trong ba đời ⇒ thỏa tiêu chí cận huyết của project.
- **reasoning:** Đường quan hệ giải thích vì sao kết luận kiểm tra được đưa ra.
- **conclusion:** Không tìm thấy: chỉ kết luận không phát hiện trong dữ liệu và phạm vi đã xét.

**Text hiển thị:**

Yêu cầu truy vấn quyết định phạm vi, dạng kết quả và cách giải thích kết luận.

Gia phả theo yêu cầu

Nhận: đối tượng, hướng truy xuất và số đời.

Trả: người, cạnh và nhãn thuộc phạm vi. Số đời tính cả đối tượng xuất phát.

Kiểm tra cặp người

Có tổ tiên chung trong ba đời ⇒ thỏa tiêu chí cận huyết của project.

Đường quan hệ giải thích vì sao kết luận kiểm tra được đưa ra.

Không tìm thấy: chỉ kết luận không phát hiện trong dữ liệu và phạm vi đã xét.

**Visual:** rule:outputs

**Notes bổ sung:** Ba đời tính cả mỗi source, tối đa hai cạnh đi lên. Kết luận nghiệp vụ là diễn giải theo tiêu chí project do người dùng xác nhận, không tự thêm field vào RelationshipResult. Không đồng nhất với pháp luật/y khoa.

**Coverage:** K04, K05

## 05 — FGM-LINK — HYBRID

**Tiêu đề:** Nối bản ghi để suy ra quan hệ gián tiếp
**Phương pháp:** giải thích cơ chế suy luận

- **message:** Nối bản ghi để suy ra quan hệ gián tiếp
- **knowledge:** C là cha/mẹ của E.
- **reasoning:** A và B là cha/mẹ của C. / Kết hợp qua cùng ID C để nối hai thế hệ.
- **conclusion:** Suy ra: A và B là ông/bà của E. / Không cần tạo quan hệ trực tiếp mới A→E.

**Text hiển thị:**

Muốn tìm đến ông/bà của E phải dùng những quan hệ nào?

Các quan hệ đã có

Qua một người trung gian

C là cha/mẹ của E.

A và B là cha/mẹ của C.
Kết hợp qua cùng ID C để nối hai thế hệ.

Suy ra: A và B là ông/bà của E.
Không cần tạo quan hệ trực tiếp mới A→E.

Cần một mô hình diễn đạt người và chuỗi quan hệ.

**Visual:** table:relations

**Notes bổ sung:** Đây là minh họa lập luận trên dữ liệu, không phải execution trace. Records vẫn có thể được quét hoặc nối.

**Coverage:** K06

## 06 — FGM-MAP — VISUALIZATION

**Tiêu đề:** Cùng dữ liệu được ánh xạ thành graph
**Phương pháp:** kiểm tra ánh xạ

- **message:** Cùng dữ liệu được ánh xạ thành graph
- **knowledge:** ID người: A, B, C, D, E, F
- **reasoning:** Mỗi người là một đỉnh; mỗi quan hệ trực tiếp là một cạnh cha/mẹ→con.
- **conclusion:** Graph giữ nguyên dữ liệu ban đầu.

**Text hiển thị:**

Mỗi người là một đỉnh; mỗi quan hệ trực tiếp là một cạnh cha/mẹ→con.

Nguồn quan hệ

ID người: A, B, C, D, E, F

Graph giữ nguyên dữ liệu ban đầu.

**Visual:** table:relations, graph:model

**Notes bổ sung:** Đối chiếu đủ người, đủ quan hệ. F vẫn là một đỉnh dù không có cạnh. Định nghĩa tổng quát tiếp theo.

**Coverage:** K07

## 07 — FGM-MODEL — CONTENT

**Tiêu đề:** Hướng cạnh giữ ý nghĩa cha/mẹ–con
**Phương pháp:** định nghĩa và giải nghĩa

- **message:** Hướng cạnh giữ ý nghĩa cha/mẹ–con
- **knowledge:** V gồm các đỉnh nhận diện bằng ID người. E gồm các cặp có thứ tự (p, c).
- **reasoning:** p→c nghĩa p là cha/mẹ của c. Đảo chiều sẽ đổi nghĩa quan hệ.
- **conclusion:** Chuỗi A→C→E diễn đạt A là tổ tiên của E qua C.

**Text hiển thị:**

Graph là mô hình quan hệ; thuộc tính người không thay thế cấu trúc cạnh.

G = (V, E)

V gồm các đỉnh nhận diện bằng ID người. E gồm các cặp có thứ tự (p, c).

Gender là thuộc tính; mỗi ID vẫn tương ứng một người.

Vì sao cạnh có hướng?

p→c nghĩa p là cha/mẹ của c. Đảo chiều sẽ đổi nghĩa quan hệ.

Chuỗi A→C→E diễn đạt A là tổ tiên của E qua C.

Truy xuất đi lên đọc ngược chiều cạnh lưu, không đảo dữ liệu.

**Visual:** rule:definition

**Notes bổ sung:** Phân biệt tập cạnh E với Person ID E qua ngữ cảnh. Định nghĩa giúp diễn đạt những chuỗi quan hệ vừa kết hợp từ records.

**Coverage:** K07, K08

## 08 — FGM-VIEW — HYBRID

**Tiêu đề:** Gia phả chọn đúng người trong phạm vi
**Phương pháp:** áp dụng quy tắc

- **message:** Gia phả chọn đúng người trong phạm vi
- **knowledge:** Kết quả: E, C, A, B.
- **reasoning:** Đi lên tối đa 2 cạnh nên tới C, A, B. / D là con của A/B, không là tổ tiên E.
- **conclusion:** View giữ người, cạnh và nhãn / đúng phạm vi yêu cầu.

**Text hiển thị:**

Query minh họa: tổ tiên E, hướng ANCESTORS, ba đời tính cả E.

Gia phả của E

Kết quả: E, C, A, B.

Cạnh: C→E, A→C, B→C.

Đi lên tối đa 2 cạnh nên tới C, A, B.
D là con của A/B, không là tổ tiên E.

F chưa có quan hệ liên quan.

View giữ người, cạnh và nhãn
đúng phạm vi yêu cầu.

**Visual:** graph:model

**Notes bổ sung:** Các vai trò theo ví dụ: E bản thân, C cha/mẹ, A/B ông/bà. Tập kết quả là suy luận minh họa theo contract, không Java execution.

**Coverage:** K04, K09

## 09 — FGM-CHECK — HYBRID

**Tiêu đề:** Bằng chứng dẫn tới kết luận kiểm tra
**Phương pháp:** lập luận từ bằng chứng

- **message:** Bằng chứng dẫn tới kết luận kiểm tra
- **knowledge:** Tổ tiên chung: A và B.
- **reasoning:** Cả hai cùng tới A/B trong 2 cạnh. / Bằng chứng thỏa tiêu chí đã đặt.
- **conclusion:** Phát hiện theo tiêu chí cận huyết / trong phạm vi project.

**Text hiển thị:**

Cặp E/D: kiểm tra hôn nhân cận huyết trong phạm vi ba đời của project.

Đọc đường đi lên

E → C → A       D → A
E → C → B       D → B

Đọc ngược chiều cạnh lưu.

Tổ tiên chung: A và B.

Cả hai cùng tới A/B trong 2 cạnh.
Bằng chứng thỏa tiêu chí đã đặt.

Phát hiện theo tiêu chí cận huyết
trong phạm vi project.

**Visual:** graph:model

**Notes bổ sung:** Không thêm cạnh hôn nhân cho E/D. Đây là cặp được kiểm tra, không phải quan hệ mới trong graph. Không đồng nhất kết luận project với pháp luật hoặc y khoa.

**Coverage:** K05, K10

## 10 — FGM-DAG — HYBRID

**Tiêu đề:** Chu trình có hướng gây tự mâu thuẫn
**Phương pháp:** lập luận tổng quát và phản ví dụ

- **message:** Chu trình có hướng gây tự mâu thuẫn
- **knowledge:** DAG: graph có hướng không có / chu trình có hướng.
- **reasoning:** Một chuỗi con cháu khép kín / đưa người xuất phát về chính mình: / người đó là tổ tiên của chính mình.
- **conclusion:** DAG là điều kiện cần, chưa thay / mọi quy tắc kiểm tra hợp lệ khác.

**Text hiển thị:**

Phản ví dụ giả định: thêm E→A. Cạnh này không thuộc dữ liệu gốc.

A → C → E → A

Một chuỗi con cháu khép kín
đưa người xuất phát về chính mình:
người đó là tổ tiên của chính mình.

Lập luận đúng với mọi chu trình
có hướng, không chỉ ví dụ này.

DAG: graph có hướng không có
chu trình có hướng.

DAG là điều kiện cần, chưa thay
mọi quy tắc kiểm tra hợp lệ khác.

**Visual:** graph:model

**Notes bổ sung:** Đường có độ dài dương; không nhầm path source dài0 với quan hệ tổ tiên tự mâu thuẫn. Tổng quát mọi directed cycle làm một người tự là tổ tiên qua chuỗi cạnh.

**Coverage:** K11

## 11 — FGM-TREE — HYBRID

**Tiêu đề:** DAG không nhất thiết là cây có gốc
**Phương pháp:** so sánh theo tiêu chí

- **message:** DAG không nhất thiết là cây có gốc
- **knowledge:** Tree: mỗi đỉnh khác gốc có / một cạnh vào, toàn cây liên thông.
- **reasoning:** C/D có hai cạnh vào; F tách biệt. / Graph này không thỏa cấu trúc tree.
- **conclusion:** Nhiều nhánh riêng nó vẫn có thể là tree.

**Text hiển thị:**

Đã bỏ E→A, trở lại đúng năm cạnh gốc. So sánh với cây có gốc hướng ra.

Đối chiếu cấu trúc

Tree: mỗi đỉnh khác gốc có
một cạnh vào, toàn cây liên thông.

C/D có hai cạnh vào; F tách biệt.
Graph này không thỏa cấu trúc tree.

A–C–B–D–A chỉ là vòng
khi bỏ hướng, không là directed cycle.

Nhiều nhánh riêng nó vẫn có thể là tree.

**Visual:** graph:model

**Notes bổ sung:** Không kết luận từ giao cắt cạnh. F chỉ chưa có quan hệ được ghi nhận, không chứng minh không có họ hàng ngoài dữ liệu. Không nhân đôi node để ép tree.

**Coverage:** K12

## 12 — FGM-STORAGE — CONTENT

**Tiêu đề:** Mô hình và chỉ mục có vai trò riêng
**Phương pháp:** phân biệt khái niệm

- **message:** Mô hình và chỉ mục có vai trò riêng
- **knowledge:** Graph mô tả người, quan hệ và đường đi.
- **reasoning:** Đổi cách nhóm cạnh không thay đổi những quan hệ đã ghi nhận.
- **conclusion:** Chọn khóa nhóm theo nhu cầu: lấy con hay lấy cha/mẹ trực tiếp.

**Text hiển thị:**

Cùng dữ liệu quan hệ có thể được tổ chức theo các khóa truy cập khác nhau.

Records

Ghi người và từng quan hệ trực tiếp.

Graph

Graph mô tả người, quan hệ và đường đi.

Chỉ mục

Nhóm cùng tập cạnh để phục vụ hướng truy cập.

Đổi cách nhóm cạnh không thay đổi những quan hệ đã ghi nhận.

FamilyGraph lưu persons/edges; builder dựng map chứa edge objects.

Chọn khóa nhóm theo nhu cầu: lấy con hay lấy cha/mẹ trực tiếp.

**Visual:** rule:records, rule:graph

**Notes bổ sung:** Đối chiếu tĩnh FamilyGraph.java và FamilyTreeBuilder.java. Bảng ID tiếp theo là biểu diễn dạy học, không khẳng định source lưu list ID y hệt.

**Coverage:** K13

## 13 — FGM-CHILDREN — HYBRID

**Tiêu đề:** Danh sách con nhóm theo cha/mẹ
**Phương pháp:** giải thích cơ chế

- **message:** Danh sách con nhóm theo cha/mẹ
- **knowledge:** p→c: đưa c vào children[p].
- **reasoning:** A→C và A→D cùng vào hàng A.
- **conclusion:** Danh sách con nhóm theo cha/mẹ

**Text hiển thị:**

p→c: đưa c vào children[p].

Danh sách con

A→C và A→D cùng vào hàng A.

**Visual:** table:children, graph:model

**Notes bổ sung:** Bảng đã hoàn chỉnh, ∅ có nghĩa không có con được ghi nhận; không nhầm hàng chưa điền với rỗng. Mọi cạnh của graph vào đúng một hàng; tổng mục kề bằng m.

**Coverage:** K14

## 14 — FGM-PARENTS — HYBRID

**Tiêu đề:** Chỉ mục ngược hỗ trợ tra cha/mẹ
**Phương pháp:** cơ chế và đối chiếu

- **message:** Chỉ mục ngược hỗ trợ tra cha/mẹ
- **knowledge:** p→c: đưa p vào parents[c].
- **reasoning:** Với C→E: children[C]=[E], parents[E]=[C]. Cạnh dữ liệu giữ nguyên hướng.
- **conclusion:** Tra nhiều thế hệ vẫn phải nối tiếp.

**Text hiển thị:**

Với C→E: children[C]=[E], parents[E]=[C]. Cạnh dữ liệu giữ nguyên hướng.

Danh sách cha/mẹ

p→c: đưa p vào parents[c].
Tra nhiều thế hệ vẫn phải nối tiếp.

**Visual:** table:parents, graph:model

**Notes bổ sung:** Có thể quét records để tìm cha/mẹ hoặc tổ chức sẵn chỉ mục ngược. Một lookup lấy cha/mẹ trực tiếp không trả mọi tổ tiên. Không đảo arrowhead trong graph.

**Coverage:** K15

## 15 — FGM-SPACE — CONTENT

**Tiêu đề:** Bộ nhớ tăng theo số đỉnh và cạnh
**Phương pháp:** suy ra độ phức tạp

- **message:** Bộ nhớ tăng theo số đỉnh và cạnh
- **knowledge:** n = |V|, m = |E|
- **reasoning:** Mỗi cạnh vào một danh sách theo cha/mẹ nên tổng mục kề bằng m: O(m).
- **conclusion:** Hai chỉ mục có 2n phần quản lý và 2m mục kề, vẫn cùng bậc O(n + m).

**Text hiển thị:**

Đếm graph/chỉ mục, với ID và tham chiếu có kích thước hằng số.

n = |V|, m = |E|

n danh sách

Mỗi đỉnh có một phần quản lý danh sách: O(n).

m mục kề

Mỗi cạnh vào một danh sách theo cha/mẹ nên tổng mục kề bằng m: O(m).

O(n) + O(m) = O(n + m)

Hai chỉ mục có 2n phần quản lý và 2m mục kề, vẫn cùng bậc O(n + m).

Ví dụ: 6 hàng, 5 mục mỗi chỉ mục. Không đếm mọi path của query.

**Visual:** 

**Notes bổ sung:** Tổng outdegree bằng m vì mỗi cạnh có đúng một đầu cha/mẹ. Hai chỉ mục lưu tham chiếu đến cùng m quan hệ, không tạo 2m quan hệ. Không phải số byte, bộ nhớ mọi thuộc tính người hoặc toàn thuật toán query.

**Coverage:** K16
