# Danh sách slide — Family Graph Modeling

24 slide vật lý cho 9 narrative step. Các trạng thái reveal được tách thành slide tĩnh để mở trực tiếp trong PowerPoint, không phụ thuộc animation. Đây là một section, không phải toàn bộ bài.

| Slide | Step | Tiêu đề | Nhiệm vụ nhận thức |
|---|---|---|---|
| 01 | N1 | Bản ghi lưu từng quan hệ | Nhìn rõ records đang chứa người và quan hệ trực tiếp. |
| 02 | N1 | ID nối người với quan hệ | Hiểu một quan hệ trực tiếp và vai trò của ID. |
| 03 | N2 | Tìm tổ tiên bắt đầu từ E | Nhận ra câu hỏi nhiều thế hệ cần nối tiếp việc tra cứu. |
| 04 | N2 | Đi qua C để tìm thế hệ trước | Thấy sự phụ thuộc giữa hai lượt tra cứu và vai trò người trung gian. |
| 05 | N2 | Câu trả lời cần nối các bản ghi | Thiết lập nhu cầu mô hình hóa trước khi đưa vào định nghĩa graph. |
| 06 | N3 | Mỗi người trở thành một đỉnh | Ánh xạ đủ mỗi người vào một đỉnh và giữ thuộc tính gender. |
| 07 | N3 | Quan hệ trực tiếp tạo cạnh | Hiểu ý nghĩa hướng cạnh từ một quan hệ cụ thể. |
| 08 | N3 | Đồ thị giữ nguyên các quan hệ | Chốt đồ thị có hướng là cách diễn đạt cấu trúc quan hệ vừa truy xuất. |
| 09 | N4 | Phạm vi query chọn một phần graph | Hiểu query tạo một view có phạm vi, không lấy toàn bộ thành phần liên thông. |
| 10 | N4 | Đường đi cung cấp bằng chứng | Phân biệt kết luận về quan hệ với đường đi làm bằng chứng. |
| 11 | N4 | Hai tổ tiên chung có đủ bằng chứng | Thấy tập tổ tiên chung và toàn bộ bốn đường chứng minh trong phạm vi. |
| 12 | N4 | Hai query trả hai dạng kết quả | Chốt khác biệt giữa family view và tổ tiên chung, cùng giới hạn kết luận. |
| 13 | N5 | Một cạnh có thể làm sai nghĩa tổ tiên | Hiểu vì sao mô hình gia phả phải tránh chu trình có hướng. |
| 14 | N5 | DAG loại chu trình có hướng | Chốt định nghĩa DAG và khôi phục dữ liệu trước khi so sánh tree. |
| 15 | N6 | Một người có thể có nhiều phụ huynh | Hiểu vì sao DAG không mặc định là rooted tree. |
| 16 | N6 | Bỏ hướng làm đổi cách đọc vòng | Phân biệt vòng trong graph bỏ hướng với chu trình có hướng. |
| 17 | N6 | Không liên thông vẫn có thể hợp lệ | Nhận ra mô hình không bắt buộc liên thông hoặc có một gốc. |
| 18 | N7 | Nhóm cạnh theo người cha/mẹ | Thấy một cạnh được tổ chức vào outgoing adjacency list. |
| 19 | N7 | Một hàng gom nhiều người con | Hiểu grouping theo khóa và tổng mục láng giềng. |
| 20 | N7 | Danh sách kề giữ đủ năm cạnh | Đọc adjacency list hoàn chỉnh và giữ đỉnh không có cạnh. |
| 21 | N8 | Cùng cạnh cho hai cách tra cứu | Hiểu chỉ mục ngược thay cách truy cập chứ không thay quan hệ. |
| 22 | N8 | Chỉ mục ngược giữ nguyên quan hệ | Đọc chỉ mục ngược đầy đủ và phân biệt model với cấu trúc tra cứu. |
| 23 | N9 | Bộ nhớ theo đỉnh và cạnh | Hiểu O(n+m) từ phép đếm cụ thể, không học thuộc công thức. |
| 24 | N9 | Hai chỉ mục vẫn tốn O(n+m) | Khép mạch records→graph→chỉ mục→truy xuất và giới hạn chi phí. |

## Vì sao chia thành các nhóm này

- **01–02 / N1:** đọc records rồi nhận diện một quan hệ trực tiếp; giữ nguyên hai bảng để không phải học lại dữ liệu.
- **03–05 / N2:** theo C→E, tiếp A/B→C rồi chốt việc nối bản ghi; chưa đưa thuật ngữ graph trước nhu cầu truy xuất.
- **06–08 / N3:** người→đỉnh, một quan hệ→cạnh, rồi toàn graph và G=(V,E); tách ánh xạ khỏi định nghĩa đầy đủ.
- **09–12 / N4:** phần gia phả của E, bằng chứng tổ tiên chung lần lượt A rồi A/B, cuối cùng đối chiếu mục tiêu và output. Graph giữ vị trí; mỗi trạng thái có label riêng, không chỉ mã hóa bằng màu.
- **13–14 / N5:** phản ví dụ E→A được đánh dấu giả định, sau đó bỏ cạnh đó và chốt DAG; không để trạng thái lỗi lan sang các slide sau.
- **15–17 / N6:** tách ba phân biệt: nhiều phụ huynh, vòng khi bỏ hướng khác chu trình có hướng, và F không liên thông. Cùng graph tránh đổi dữ liệu để chứng minh từng ý.
- **18–20 / N7:** dựng một mục children, mở rộng một hàng, rồi bảng đầy đủ; phân biệt Chưa dựng với ∅.
- **21–22 / N8:** cùng C→E cho hai cách tra cứu, sau đó parents đầy đủ; không đảo mũi tên graph để minh họa chỉ mục ngược.
- **23–24 / N9:** đếm một chỉ mục trước, rồi hai chỉ mục; giữ bảng chính xác đủ hàng thay vì nhét graph và cả hai bảng lên cùng một slide.

Lời giải thích, giả định và provenance nằm trong speaker notes; xem [slide-list.json](slide-list.json) để đọc đầy đủ speech của mỗi trạng thái.
