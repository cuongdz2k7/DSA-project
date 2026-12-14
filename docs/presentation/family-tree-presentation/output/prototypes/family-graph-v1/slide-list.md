# Danh sách slide và mục tiêu truyền đạt

Prototype chỉ N1–N3; 8 frame tĩnh là lựa chọn kiểm chứng của lượt này, không cố định số slide section.

| Frame | Step | Nội dung | Mục tiêu |
|---|---|---|---|
| 01 | N1 | Bản ghi lưu từng quan hệ | Nhìn rõ records đang chứa người và quan hệ trực tiếp. |
| 02 | N1 | ID nối người với quan hệ | Hiểu một quan hệ trực tiếp và vai trò của ID. |
| 03 | N2 | Tìm tổ tiên bắt đầu từ E | Nhận ra câu hỏi nhiều thế hệ cần nối tiếp việc tra cứu. |
| 04 | N2 | Đi qua C để tìm thế hệ trước | Thấy sự phụ thuộc giữa hai lượt tra cứu và vai trò người trung gian. |
| 05 | N2 | Câu trả lời cần nối các bản ghi | Thiết lập nhu cầu mô hình hóa trước khi đưa vào định nghĩa graph. |
| 06 | N3 | Mỗi người trở thành một đỉnh | Ánh xạ đủ mỗi người vào một đỉnh và giữ thuộc tính gender. |
| 07 | N3 | Quan hệ trực tiếp tạo cạnh | Hiểu ý nghĩa hướng cạnh từ một quan hệ cụ thể. |
| 08 | N3 | Đồ thị giữ nguyên các quan hệ | Chốt đồ thị có hướng là cách diễn đạt cấu trúc quan hệ vừa truy xuất. |

## Slide–Speech Separation

Các điều kiện cần nhìn, dữ liệu và câu hỏi nằm trên slide; diễn giải chi tiết được lưu bằng native speaker notes trong PPTX và trường `speech` của slide-list.json. Không dùng ghi chú như bằng chứng chạy Java.

## Progressive disclosure

- N1: frame01 records trung tính → frame02 đối chiếu C/E với hàng C–E.
- N2: frame03 tìm C từ E → frame04 tìm A/B từ C → frame05 chốt nhu cầu giữ người, hướng, phạm vi và bằng chứng.
- N3: frame06 sáu node → frame07 một cạnh C→E có chỉ báo đang ánh xạ → frame08 đủ năm cạnh và G=(V,E).
- Không có animation, cover, disclaimer, end slide hoặc nội dung N4–N9.
