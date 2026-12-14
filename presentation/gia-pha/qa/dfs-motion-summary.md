# DFS, công thức và motion — bàn giao

## Kết quả

- Deck 39 slide. Thuật toán bằng lời ở 21; trace cũ A–I ở 22 với hai chế độ cycle/DAG; VISITED, khôi phục chu trình và chứng minh độ phức tạp ở 23–25.
- Trace cũ giữ ID `dfs-trace-cycle`, fixture và thuật toán. Cycle trả D–F–G–D; DAG bỏ G→D, confetti chỉ khi duyệt xong.
- Node giữ nhóm tọa độ riêng; hiệu ứng pop đặt trong visual. Cạnh có path draw, giữ hiệu ứng đang hoạt động và bổ sung phần thiếu.
- Bảng/panel chỉ reveal lúc vào slide. Chuyển bước cập nhật số liệu và highlight; không pop hoặc reveal lại bảng. Queue/stack/node/cạnh vẫn chuyển động theo hành động.
- `math-content.js` chuẩn hóa công thức thành data-math LaTeX, dùng KaTeX cục bộ. Nội dung sinh theo bước và các tương tác cũ cũng được render. Đã sửa selector thẻ bộ nhớ để không ảnh hưởng span bên trong KaTeX.
- Build từ manifest và nguồn tác giả; không chỉnh riêng HTML đầu ra. Tái sinh giữ trace tại vị trí 22.

## Bằng chứng kiểm định

- `math-static-report.json`: 73 công thức ban đầu; 234 snapshot; 5 nhóm bảng không có hiệu ứng lặp sau bước; 15 ảnh ở ba viewport.
- `dfs-refresh-report.json`: 11 kiểm tra; 42 ảnh; không lỗi layout/browser; kiểm tra pop trên bản sao, Pause/Reset/rời slide và cả hai mode DFS.
- `motion-coverage-after.json`: 39 slide, không thiếu hiệu ứng entry node/cạnh/thẻ.
- Hồi quy: family-view 44, consolidated 189, Kahn 48, deck tổng thể 103 kiểm tra. Các báo cáo và ảnh nằm trong qa/.
- Đã xem ảnh slide 21, chứng minh DFS/Kahn và quy tắc label; kiểm tra công thức, dock và bố cục tại 1920×1080, 1440×900, 1366×768.

Các kết quả trên là kiểm định HTML và mô phỏng trình duyệt offline. Không chạy Java.
