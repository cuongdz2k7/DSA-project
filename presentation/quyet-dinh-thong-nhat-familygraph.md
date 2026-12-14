# Quyết định thống nhất cho bước build FamilyGraph

Tài liệu này lưu các quyết định đã chốt để tra cứu khi triển khai và tích hợp. Nó bổ sung cách hiểu thống nhất cho hợp đồng hiện có; không thay thế toàn bộ hợp đồng model hay hợp đồng input.

## Phạm vi project hiện tại

Project hiện tại là thư mục `presentation/`. Các tài liệu kế hoạch và hợp đồng được cung cấp để làm ngữ cảnh nằm bên ngoài phạm vi thư mục này; chúng không phải file nội bộ hay dependency của project presentation. Những quyết định bên dưới được ghi lại để dùng khi cần, không khẳng định các tài liệu nguồn đã được đưa vào project.

## Phạm vi bài toán

- Đồ thị gia phả là DAG có hướng; cạnh `parentId -> childId` biểu diễn quan hệ cha/mẹ đến con.
- Có hai luồng: truy vấn cây gia phả theo target/số đời/hướng, và kiểm tra tổ tiên chung trong phạm vi ba đời.
- Nhóm 1 và nhóm 2 nhận dữ liệu đã chuẩn hóa; chỉ pipeline Nhóm 3 đọc raw input và kiểm tra hợp lệ.

## Quyết định 1: Trả tất cả đường đến tổ tiên chung

`checkRelationship` trả **tất cả các đường hợp lệ** từ mỗi người được truy vấn đến mỗi tổ tiên chung trong phạm vi ba đời. Không chỉ giữ đường ngắn nhất.

- Phạm vi ba đời gồm chính người đó, cha/mẹ và ông/bà; mỗi đường từ người nguồn có tối đa hai cạnh.
- Mỗi `RelationshipPath.nodeIds` đi từ người nguồn lên tổ tiên, ngược chiều cạnh được lưu trong graph.
- `commonAncestorIds` được sắp theo ID tăng dần.
- Các đường được nhóm theo tổ tiên chung; trong mỗi nhóm, đường của `firstPersonId` đứng trước đường của `secondPersonId`.
- Giữ thứ tự ổn định cho các đường trong cùng nhóm. Khi triển khai, dùng thứ tự khám phá xác định theo thứ tự cạnh đầu vào; không loại đường chỉ vì có đường khác ngắn hơn.

Đây là lựa chọn thống nhất thay cho mô tả cũ “một đường ngắn nhất cho mỗi cặp người nguồn–tổ tiên”.

## Quyết định 2: Vị trí hiển thị khi một người có nhiều level

Một người có thể xuất hiện ở nhiều độ lệch thế hệ so với target do có nhiều đường quan hệ. Khi vẽ cây gia phả:

- Hiển thị mỗi người **một lần**, tại level xa target nhất: chọn `relationLevel` có trị tuyệt đối lớn nhất.
- Level dương là phía tổ tiên; level âm là phía hậu duệ; level 0 là target.
- Giữ tất cả nhãn quan hệ hợp lệ của người đó. Quy tắc chọn vị trí chỉ ảnh hưởng cách bố trí hình, không xóa các level, nhãn hay cạnh còn lại khỏi kết quả thuật toán.
- Không thêm một `level` duy nhất vào model kết quả chỉ để phục vụ bố trí. Web có thể lấy các độ lệch từ `RelationLabel.generationOffset()` và chọn độ lệch xa nhất.
- Cạnh vẫn biểu diễn quan hệ thật trong graph; cạnh có thể nối giữa các hàng không kề nhau sau khi node được đặt theo level xa nhất.

Ví dụ: nếu một người có các level `[1, 3]` so với target, người đó chỉ được vẽ ở level `3`, nhưng vẫn giữ cả nhãn quan hệ level 1 và level 3.

## Hợp đồng hiện có cần tuân thủ khi build

- `TOPO_ORDER` chỉ đảm bảo cha/mẹ đứng trước con; không dùng thứ tự topo để suy ra hàng thế hệ.
- `FamilyNode.relationLevels` giữ mọi độ lệch có dấu trước bước labeling. `LabeledPerson` giữ mọi nhãn quan hệ; `RelationLabel.generationOffset()` cung cấp độ lệch cho web.
- Thiếu dữ liệu hoặc thiếu số đời không phải lỗi; chỉ trả người và cạnh thực sự tìm được.
- Không đưa HTML, CSS, tọa độ hoặc màu sắc vào kết quả thuật toán.
- Thay đổi package, field, enum hoặc chữ ký hàm vẫn theo quy trình thay đổi hợp đồng.

## Tài liệu ngữ cảnh bên ngoài phạm vi project hiện tại

Các file này được người dùng cung cấp làm ngữ cảnh; chúng nằm ngoài thư mục `presentation/`:

- `C:\Users\Cuong\Desktop\DSA\DSA-project\docs\contracts\model-contract.md`: model/result và chữ ký hàm.
- `C:\Users\Cuong\Desktop\DSA\DSA-project\docs\contracts\huong-dan-model-va-ham.md`: hướng dẫn model và trách nhiệm từng hàm.
- `C:\Users\Cuong\Desktop\DSA\DSA-project\docs\contracts\luong-xu-ly-input.md`: parser → validator → normalizer.
- `C:\Users\Cuong\Desktop\DSA\DSA-project\Ke_hoach_chinh_sua_nhom.md`: phạm vi, phân công, output và kế hoạch tích hợp.

