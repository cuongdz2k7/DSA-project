# Chuyển động trong deck hiện tại

Bộ điều khiển nằm trong motion.js và styles/motion.css. Cấu trúc dữ liệu và kết quả vẫn do presentation.js quản lý. Các file này là implementation của deck, không phải giới hạn thiết kế cho các phần sau.

| Slide | Chuyển động chính |
|---|---|
| 01 | Tiêu đề, câu hỏi và node xuất hiện theo lớp; gradient tiêu đề dịch nhẹ |
| 02 | Mỗi mắt xích có vẽ cạnh và điểm sáng truy cập ngược |
| 03 | Ba khối input và các dòng bản ghi xuất hiện lần lượt |
| 04 | Mở phạm vi theo k=1, 2, 3; node/cạnh chuyển độ rõ |
| 05 | Xét tập P06, tập P07, rồi hiện phần giao |
| 06 | Nhãn bản ghi tới node; cạnh được tạo tích lũy; hoàn thiện graph |
| 07 | Điểm sáng đi xuôi hoặc ngược, giữ nguyên mũi tên gốc |
| 08 | Vẽ cạnh thử tạo chu trình và nhấn mạnh thông báo từ chối |
| 09 | Lần lượt nhấn hai phụ huynh và tổ tiên dùng chung |
| 10–11 | Chọn hàng kề, vẽ cạnh, đối chiếu ID giữa graph và bảng |
| 12 | Hiện lần lượt mục đỉnh, tham chiếu cạnh, hai chỉ mục và công thức |
| 13 | Các kết luận và chuyển tiếp hiện theo nhịp |

Điều khiển toàn cục: Phát/Dừng minh họa, Bắt đầu lại, Hiện đầy đủ. Các lựa chọn trực tiếp trong slide tiếp tục hoạt động và dừng lượt phát tự động. Rời slide hủy các bước đang chờ.

Khi bật giảm chuyển động, nội dung và các trạng thái vẫn dùng được; bộ điều khiển không tạo animation tùy chỉnh.
