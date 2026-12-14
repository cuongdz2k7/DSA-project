# Kiểm định thiết kế lại Topo/Kahn — 2026-10-23

## Phạm vi và kết quả

- Deck: 31 slide. Giữ nguyên SHA256, ID và thứ tự của 22 nguồn slide đầu.
- Phần mới: hai slide chuyển phần và bảy slide nội dung/mô phỏng.
- Mạch giải thích: mục tiêu bố trí → định nghĩa topo → indeg/FIFO → vòng lặp bằng lời → trace → chứng minh chi phí → dựng Family Tree.
- Tên hiển thị thống nhất là topoOrder. topOrder chỉ còn là alias tương thích trong dữ liệu mô phỏng.
- Fixture giữ tám người, tám cạnh. Topo cuối: P01, P02, P03, P04, P05, P06, P07, P08.
- Đã đối chiếu mọi đường đến P08: P05 có mức +1/+2; P01/P02 có mức +2/+3. Mỗi người hiển thị một lần ở mức xa nhất và giữ đủ nhãn.

## Kiểm tra đã thực hiện

| Lệnh | Kết quả |
|---|---|
| node qa/verify-kahn.cjs | 48 kiểm tra; 40 sự kiện; 68 ảnh; không lỗi bố cục được phát hiện |
| node qa/verify-kahn-playback.cjs | 10 kiểm tra; chạy autoplay hết 40 bước; Pause/Resume cả morph cuối |
| node qa/verify-consolidated.cjs | 182 kiểm tra; pipeline, DFS, giới tính, Normalize, dock, alias, offline; không lỗi JS/bố cục được phát hiện |
| node qa/verify.cjs | 95 kiểm tra; 31 slide; 55 trạng thái; 40 ảnh |
| node qa/verify-motion.cjs | 23 kiểm tra hồi quy; 13 slide có motion nội dung |

Chạy bằng Chrome headless, offline. Ảnh và chuyển động được kiểm tra tại 1920×1080, 1440×900, 1366×768.

Kiểm tra trạng thái riêng với kiểm tra diễn biến: điểm sáng chạy trên cạnh trước khi indeg đổi; enqueue chỉ sau 0; nhóm translate không bị scale; Pause giữ tọa độ; Reset/Previous/rời slide không nhận cập nhật cũ. Chuyển bố cục thu thẻ thành điểm màu rồi mở lại để nhãn không đè nhau khi di chuyển.

Đã xem ảnh các layout mới và ảnh đầu/giữa/cuối đại diện, gồm trace ở 1366×768, phần thuật toán, bảng chi phí, chuyển cảnh và hình gia phả có đủ nhãn.

## Tệp kiểm định

- kahn-report.json
- kahn-playback-report.json
- consolidated-report.json
- motion-report.json
- redesign-renders/: ảnh phần Topo/Kahn
- consolidated-renders/ và renders/: ảnh hồi quy

## Giới hạn

Đây là kết quả HTML và mô phỏng JavaScript trong trình duyệt. Không sửa hoặc chạy backend Java. Các kết quả kiểm tra hình học không thay thế đánh giá khả năng đọc trên máy chiếu thực tế.
