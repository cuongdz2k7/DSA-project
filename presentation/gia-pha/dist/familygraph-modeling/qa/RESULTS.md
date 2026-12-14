# Kết quả kiểm định — bản chuyển động, 2026-10-22

- PASS: 13 slide, 55 trạng thái tương tác, 80 kiểm tra nội dung/chức năng.
- PASS: 23 kiểm tra motion ở chế độ chuyển động bình thường và chế độ giảm chuyển động.
- Đo được animation nội dung thực sự đang chạy ở cả 13 slide; không dùng số lượng data-anim để thay cho kiểm định runtime.
- SVG và node giữ nguyên DOM qua các lần lựa chọn; chuyển màu/độ rõ, vẽ cạnh, điểm sáng và đối chiếu bản ghi được phát đúng sau thao tác.
- Chuỗi mô hình hóa tạo đủ 8 người và 8 cạnh; các cạnh đã thêm vẫn còn khi thêm cạnh tiếp theo.
- Tổ tiên chung được xét theo hai tập trước khi hiện phần giao P01, P02.
- Kiểm tra phát, dừng, bắt đầu lại, hiện đầy đủ, rời slide giữa chuỗi, thao tác nhanh, timer cũ và dọn phần tử chuyển động.
- Điểm sáng truy cập ngược đi từ con lên phụ huynh, trong khi chiều mũi tên của cạnh gốc giữ nguyên.
- Kiểm tra lại ID, dữ liệu, giới hạn ba đời, tất cả đường trong giới hạn, level xa nhất, notes, overview, presenter đồng bộ slide và trạng thái minh họa và canvas ở 1920×1080, 1366×768, 1440×900.
- Không lỗi JavaScript, request HTTP(S) hoặc asset bị thiếu trong các lượt kiểm tra offline.
- Đã xem ảnh bước chuyển dữ liệu, tạo cạnh, phần giao, phản ví dụ và đếm bộ nhớ; có GIF ghi từ browser thật.
- Trong vòng QA đã phát hiện và sửa vùng bản ghi không nhận click sau khi chuyển slide nhanh; QA motion dùng click thật. Slider cũng được đồng bộ với k=1 ban đầu.

Chi tiết: report.json và motion-report.json. Chạy lại: node qa/verify.cjs và node qa/verify-motion.cjs. Ảnh: renders/. Xem trước: motion-preview.gif. Nguồn trước vòng sửa: backups/before-motion/.

Đây là kiểm định trình duyệt/mô phỏng JavaScript, không xác nhận Java backend. Chưa thử trên máy chiếu vật lý.
