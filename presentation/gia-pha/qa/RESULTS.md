# Kết quả kiểm định presentation

Cập nhật 2026-10-23. Deck có 22 slide: giữ các nội dung và ID ổn định, thêm ba divider và sáu slide input/DFS; phần DFS gồm đúng hai slide.

## Kết quả

- `verify-consolidated.cjs`: 175 kiểm tra đạt; 58 ảnh render và 56 điểm kiểm tra bố cục. Không có lỗi JavaScript, request ngoài, asset thiếu hoặc vấn đề hình học tại 1920×1080, 1440×900 và 1366×768.
- `verify.cjs`: đạt trên 22 slide, 55 trạng thái tương tác, 86 assertion và 31 ảnh render.
- `verify-motion.cjs`: 23 kiểm tra animation đạt cho 13 slide gốc.
- `verify-input.cjs`: đạt; đây là wrapper chạy bộ kiểm tra consolidated.
- Một dock điều khiển dùng chung được xác nhận trên các slide mô phỏng. Chuyển slide liên tiếp khôi phục đúng thanh vào slide cũ, không tích tụ bản sao.
- Generator chạy liên tiếp hai lần vẫn tạo 22 ID duy nhất và giữ đủ 13 nguồn slide đã kiểm kê.
- Đã xem ảnh render divider, pipeline, DFS lý thuyết, chu trình và DAG ở các viewport kiểm định. Slide lý thuyết DFS đã được nén responsive để phần pseudocode, invariant, chứng minh và độ phức tạp không chồng lên nhau.
- Cycle `[D,F,G,D]` tô đúng ba cạnh đỏ; biến thể DAG duyệt hết và hoàn tất màu xanh. Các node gia phả/DFS hiển thị ID và giới tính; fixture DFS dùng `UNKNOWN`.

## Chạy lại

Từ thư mục `gia-pha/`:

```text
node author-consolidated.cjs
node build.cjs
node qa/verify-consolidated.cjs
node qa/verify.cjs
node qa/verify-motion.cjs
```

Báo cáo JSON và ảnh nằm trong `qa/`; ảnh đa viewport nằm trong `qa/consolidated-renders/`. `verify.cjs` dùng reduced motion để xác nhận trạng thái cuối vẫn rõ; motion suite kiểm tra chuyển động bình thường và reduced motion.

Đây là kiểm định trình duyệt và mô phỏng JavaScript, không chạy hoặc xác nhận Java backend. Chưa kiểm tra trên máy chiếu vật lý.

## Lịch sử

Các báo cáo trước đây về deck 28 slide hoặc 19 slide được giữ trong lịch sử báo cáo/commit; chúng không mô tả phiên bản 22 slide hiện hành.
