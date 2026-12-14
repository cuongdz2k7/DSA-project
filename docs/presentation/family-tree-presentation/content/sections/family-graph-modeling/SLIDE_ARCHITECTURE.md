# Content–Visual Architecture v2

G1–G4: người dùng đã duyệt; Specs và thực thi theo ủy quyền. Kiến thức/visual được phân bổ trước Specs. Không dùng Storyboard làm danh sách physical slides.

## 01 — FGM-MOT — CONTENT

**Thông điệp:** Quan hệ gián tiếp cần được kiểm tra

- **message:** Quan hệ gián tiếp cần được kiểm tra
- **knowledge:** Một người muốn xem nhánh tổ tiên. Một cặp người cần kiểm tra hôn nhân cận huyết.
- **reasoning:** Ghi chép xác nhận từng quan hệ trực tiếp. Câu trả lời lại phụ thuộc nhiều quan hệ nối tiếp.
- **conclusion:** Cần kết hợp đúng quan hệ, giới hạn phạm vi và giữ căn cứ cho kết luận.

**Visual:** none:nội dung tự mang lập luận

**Vai trò narrative:** M: Quan hệ gián tiếp cần được kiểm tra

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K01

## 02 — FGM-PROB — CONTENT

**Thông điệp:** Một mô hình phục vụ hai yêu cầu

- **message:** Một mô hình phục vụ hai yêu cầu
- **knowledge:** Kiểm tra hôn nhân cận huyết
- **reasoning:** Hai yêu cầu dùng cùng quan hệ, nhưng cần hai dạng kết quả khác nhau.
- **conclusion:** Trước khi chọn mô hình, cần xác định dữ liệu nhận vào và kết quả phải trả.

**Visual:** none:nội dung tự mang lập luận

**Vai trò narrative:** P: Một mô hình phục vụ hai yêu cầu

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K02

## 03 — FGM-INPUT — HYBRID

**Thông điệp:** Input ghi người và quan hệ trực tiếp

- **message:** Input ghi người và quan hệ trực tiếp
- **knowledge:** ID duy nhất nhận diện một người.
- **reasoning:** Cùng ID nối đúng người giữa / bảng người và bảng quan hệ.
- **conclusion:** C là cha/mẹ của E; chưa phải / danh sách toàn bộ tổ tiên E.

**Visual:** table:persons, table:relations

**Vai trò narrative:** N1: Input ghi người và quan hệ trực tiếp

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K03

## 04 — FGM-OUTPUT — CONTENT

**Thông điệp:** Output cần kết luận cùng bằng chứng

- **message:** Output cần kết luận cùng bằng chứng
- **knowledge:** Có tổ tiên chung trong ba đời ⇒ thỏa tiêu chí cận huyết của project.
- **reasoning:** Đường quan hệ giải thích vì sao kết luận kiểm tra được đưa ra.
- **conclusion:** Không tìm thấy: chỉ kết luận không phát hiện trong dữ liệu và phạm vi đã xét.

**Visual:** none:nội dung tự mang lập luận

**Vai trò narrative:** N1: Output cần kết luận cùng bằng chứng

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K04, K05

## 05 — FGM-LINK — HYBRID

**Thông điệp:** Nối bản ghi để suy ra quan hệ gián tiếp

- **message:** Nối bản ghi để suy ra quan hệ gián tiếp
- **knowledge:** C là cha/mẹ của E.
- **reasoning:** A và B là cha/mẹ của C. / Kết hợp qua cùng ID C để nối hai thế hệ.
- **conclusion:** Suy ra: A và B là ông/bà của E. / Không cần tạo quan hệ trực tiếp mới A→E.

**Visual:** table:relations

**Vai trò narrative:** N2: Nối bản ghi để suy ra quan hệ gián tiếp

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K06

## 06 — FGM-MAP — VISUALIZATION

**Thông điệp:** Cùng dữ liệu được ánh xạ thành graph

- **message:** Cùng dữ liệu được ánh xạ thành graph
- **knowledge:** ID người: A, B, C, D, E, F
- **reasoning:** Mỗi người là một đỉnh; mỗi quan hệ trực tiếp là một cạnh cha/mẹ→con.
- **conclusion:** Graph giữ nguyên dữ liệu ban đầu.

**Visual:** table:relations, graph:model

**Vai trò narrative:** N3: Cùng dữ liệu được ánh xạ thành graph

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K07

## 07 — FGM-MODEL — CONTENT

**Thông điệp:** Hướng cạnh giữ ý nghĩa cha/mẹ–con

- **message:** Hướng cạnh giữ ý nghĩa cha/mẹ–con
- **knowledge:** V gồm các đỉnh nhận diện bằng ID người. E gồm các cặp có thứ tự (p, c).
- **reasoning:** p→c nghĩa p là cha/mẹ của c. Đảo chiều sẽ đổi nghĩa quan hệ.
- **conclusion:** Chuỗi A→C→E diễn đạt A là tổ tiên của E qua C.

**Visual:** none:nội dung tự mang lập luận

**Vai trò narrative:** N3: Hướng cạnh giữ ý nghĩa cha/mẹ–con

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K07, K08

## 08 — FGM-VIEW — HYBRID

**Thông điệp:** Gia phả chọn đúng người trong phạm vi

- **message:** Gia phả chọn đúng người trong phạm vi
- **knowledge:** Kết quả: E, C, A, B.
- **reasoning:** Đi lên tối đa 2 cạnh nên tới C, A, B. / D là con của A/B, không là tổ tiên E.
- **conclusion:** View giữ người, cạnh và nhãn / đúng phạm vi yêu cầu.

**Visual:** graph:model

**Vai trò narrative:** N4: Gia phả chọn đúng người trong phạm vi

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K04, K09

## 09 — FGM-CHECK — HYBRID

**Thông điệp:** Bằng chứng dẫn tới kết luận kiểm tra

- **message:** Bằng chứng dẫn tới kết luận kiểm tra
- **knowledge:** Tổ tiên chung: A và B.
- **reasoning:** Cả hai cùng tới A/B trong 2 cạnh. / Bằng chứng thỏa tiêu chí đã đặt.
- **conclusion:** Phát hiện theo tiêu chí cận huyết / trong phạm vi project.

**Visual:** graph:model

**Vai trò narrative:** N4: Bằng chứng dẫn tới kết luận kiểm tra

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K05, K10

## 10 — FGM-DAG — HYBRID

**Thông điệp:** Chu trình có hướng gây tự mâu thuẫn

- **message:** Chu trình có hướng gây tự mâu thuẫn
- **knowledge:** DAG: graph có hướng không có / chu trình có hướng.
- **reasoning:** Một chuỗi con cháu khép kín / đưa người xuất phát về chính mình: / người đó là tổ tiên của chính mình.
- **conclusion:** DAG là điều kiện cần, chưa thay / mọi quy tắc kiểm tra hợp lệ khác.

**Visual:** graph:model

**Vai trò narrative:** N5: Chu trình có hướng gây tự mâu thuẫn

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K11

## 11 — FGM-TREE — HYBRID

**Thông điệp:** DAG không nhất thiết là cây có gốc

- **message:** DAG không nhất thiết là cây có gốc
- **knowledge:** Tree: mỗi đỉnh khác gốc có / một cạnh vào, toàn cây liên thông.
- **reasoning:** C/D có hai cạnh vào; F tách biệt. / Graph này không thỏa cấu trúc tree.
- **conclusion:** Nhiều nhánh riêng nó vẫn có thể là tree.

**Visual:** graph:model

**Vai trò narrative:** N6: DAG không nhất thiết là cây có gốc

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K12

## 12 — FGM-STORAGE — CONTENT

**Thông điệp:** Mô hình và chỉ mục có vai trò riêng

- **message:** Mô hình và chỉ mục có vai trò riêng
- **knowledge:** Graph mô tả người, quan hệ và đường đi.
- **reasoning:** Đổi cách nhóm cạnh không thay đổi những quan hệ đã ghi nhận.
- **conclusion:** Chọn khóa nhóm theo nhu cầu: lấy con hay lấy cha/mẹ trực tiếp.

**Visual:** none:nội dung tự mang lập luận

**Vai trò narrative:** N7-N8: Mô hình và chỉ mục có vai trò riêng

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K13

## 13 — FGM-CHILDREN — HYBRID

**Thông điệp:** Danh sách con nhóm theo cha/mẹ

- **message:** Danh sách con nhóm theo cha/mẹ
- **knowledge:** p→c: đưa c vào children[p].
- **reasoning:** A→C và A→D cùng vào hàng A.
- **conclusion:** Danh sách con nhóm theo cha/mẹ

**Visual:** table:children, graph:model

**Vai trò narrative:** N7: Danh sách con nhóm theo cha/mẹ

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K14

## 14 — FGM-PARENTS — HYBRID

**Thông điệp:** Chỉ mục ngược hỗ trợ tra cha/mẹ

- **message:** Chỉ mục ngược hỗ trợ tra cha/mẹ
- **knowledge:** p→c: đưa p vào parents[c].
- **reasoning:** Với C→E: children[C]=[E], parents[E]=[C]. Cạnh dữ liệu giữ nguyên hướng.
- **conclusion:** Tra nhiều thế hệ vẫn phải nối tiếp.

**Visual:** table:parents, graph:model

**Vai trò narrative:** N8: Chỉ mục ngược hỗ trợ tra cha/mẹ

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K15

## 15 — FGM-SPACE — CONTENT

**Thông điệp:** Bộ nhớ tăng theo số đỉnh và cạnh

- **message:** Bộ nhớ tăng theo số đỉnh và cạnh
- **knowledge:** n = |V|, m = |E|
- **reasoning:** Mỗi cạnh vào một danh sách theo cha/mẹ nên tổng mục kề bằng m: O(m).
- **conclusion:** Hai chỉ mục có 2n phần quản lý và 2m mục kề, vẫn cùng bậc O(n + m).

**Visual:** none:nội dung tự mang lập luận

**Vai trò narrative:** N9: Bộ nhớ tăng theo số đỉnh và cạnh

**Nhóm/tách:** One distinct cognitive task; explanatory content and evidence grouped for direct comparison. Static highlights do not create extra slides.

**Coverage:** K16
