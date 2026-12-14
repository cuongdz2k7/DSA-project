# Kết quả mở rộng Family Tree — 2026-10-23

Đã tách slide tổng hợp trong ảnh thành sáu slide 31–36. ID kahn-family-tree vẫn mở phần bố trí cuối. Giữ nguyên nội dung/ID/thứ tự của 30 slide trước; chỉ tổng số slide trong footer thay đổi.

Nội dung được đối chiếu với báo cáo 02_family_tree_topo_labeling.md và source FamilyTreeBuilder, LabelFamilyGraph, RelationLabel; không sửa/chạy Java.

## Kiểm định

- verify-family-view.cjs: 44 kiểm tra, 60 ảnh tại 1920×1080, 1440×900, 1366×768; không lỗi JS, asset hoặc bố cục được phát hiện.
- Đối chiếu ba query với phép liệt kê route độc lập; mức, cạnh và topo đã lọc khớp.
- Diamond: hai route cùng mức chỉ enqueue một state nhưng giữ đủ bốn cạnh.
- Kiểm tra bảng nhãn, UNKNOWN và greatDegree ở cả hai dấu.
- Kiểm tra giữa animation: ancestor đi ngược cạnh, Pause giữ vị trí, đổi query và rời slide hủy lượt cũ.
- Chạy autoplay hết Builder trước khi xác nhận kết quả.
- verify-kahn.cjs: 48 kiểm tra, 40 sự kiện Kahn, 68 ảnh, đạt.
- verify-consolidated.cjs: 187 kiểm tra, không lỗi JS/bố cục được phát hiện.
- verify.cjs: 36 slide, 100 kiểm tra, 55 trạng thái, 45 ảnh, đạt.
- Chạy author-kahn.cjs rồi build.cjs giữ nguyên hash index.html.

Ảnh mới ở family-view-renders/. Kết quả chi tiết ở family-view-report.json. Đây là kiểm định HTML/mô phỏng trong Chrome offline, không phải kết quả chạy Java. Chưa đánh giá trên máy chiếu thực tế.
