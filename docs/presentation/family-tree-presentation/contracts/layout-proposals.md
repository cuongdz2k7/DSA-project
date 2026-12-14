> **Phạm vi Phase 1:** tài liệu phân tích/đề xuất được bảo toàn; không phải ruleset chính thức. Phase 2 chưa thực hiện, chưa có quy tắc nào được phê duyệt bằng việc di chuyển file.

# Layout proposals — chỉ đặc tả, chưa tạo layout/slide

Tất cả đề xuất dưới đây là **[T] phần bổ sung kỹ thuật**, giữ palette và font trong [Design System](design-system.md). Tọa độ `(x,y,w,h)` tính bằng inch trên canvas 10 × 5.625. Không thêm master/layout mới trong Phase 1. Ưu tiên dựng thành composition native trên layout 4 `TITLE_ONLY`, 11/12 biến thể trang trí hoặc 10 `BLANK`; lựa chọn phải dựa trên footprint trang trí, không dựa riêng tên layout.

## Khung chung

- Title: `(0.7874,0.4867,8.4252,0.6263)`, Prata 30 pt, đen, một dòng.
- Main content: `(0.7874,1.40,8.4252,3.60)`; nếu decoration lấn vào thì thu vùng hoặc dùng BLANK, giữ title native theo khung trên.
- Heading con Prata 20 pt; body đề xuất Roboto 16 pt; nhãn/table 14–16 pt. Các size tăng so với body template cần duyệt.
- Không thêm nền card/shadow. Căn trục, dùng khoảng trắng 0.2–0.4 in để tách nhóm.

## P1 — Family-tree diagram rộng

**Gap:** slide 21 có hierarchy mẫu nhưng chỉ là nội dung trên slide, không có master tree layout; không biểu diễn sẵn nhiều đường/cạnh chéo.

**Base:** layout 4 hoặc BLANK nếu đồ thị chạm cầu ở góc. Diagram `(0.90,1.50,8.10,3.15)`; legend `(0.90,4.75,8.10,0.25)`; tối đa 10 node, 3–4 hàng, tên ≤2 dòng. Node native ≥1.10 × 0.50 in, Roboto 14–16 pt. Cạnh 0.75–1.5 pt xám tím; node đang xét có fill nhạt, viền đen và nhãn trạng thái. Một người một node; không chốt chính sách gán hàng từ style.

**Giới hạn:** số node chỉ là budget, không đảm bảo vừa mọi tên/quan hệ. Nếu cạnh chéo che nhãn thì chia thành nhiều view với cùng ID, không thu chữ. Các hàng thế hệ không được thêm nếu nội dung chưa xác định quy tắc.

## P2 — Graph + trạng thái thuật toán

**Gap:** timeline 20/26 và hierarchy 21 không có vùng queue/stack/visited cạnh graph.

**Base:** layout 4. Diagram `(0.7874,1.45,4.75,3.45)`; trạng thái `(5.90,1.45,3.3126,3.45)`; gutter 0.3626 in. Heading vùng Prata 20 pt. Graph tối đa 7 node; bảng trạng thái tối đa 3 cột × 6 hàng, Roboto 14 pt. Một bước đang hoạt động trên mỗi slide; vị trí graph cố định qua các bước.

**Giới hạn:** không dùng một bảng cho quá nhiều cấu trúc dữ liệu; chỉ hiển thị 2–3 nhóm biến có liên quan trực tiếp đến bước hiện tại. Khi dữ liệu vượt vùng, tách slide; không dùng font nhỏ hơn budget.

## P3 — Step-by-step trace

**Gap:** timeline 5 điểm hỗ trợ tiến trình nhưng không có trước/sau, invariant và hàng hiện tại.

**Base:** layout 4/12. Step label `(0.7874,1.40,1.00,0.40)`, Prata 20 pt; thao tác `(2.05,1.40,7.1626,0.55)`, Roboto 16 pt; bảng native `(0.7874,2.10,8.4252,2.50)`; invariant/kết quả cục bộ `(0.7874,4.75,8.4252,0.35)`.

**Density:** tối đa 6 hàng dữ liệu, 4 cột; tối đa 12 từ trong mô tả thao tác; một invariant ngắn. Highlight một hàng bằng soft-fill/viền, không nhuộm toàn bộ bảng. Nếu có graph đồng thời, dùng P2 thay vì ép cả hai kiểu vào P3.

## P4 — Input / Query / Output contract

**Gap:** hai cột prose slide 6/8 có sẵn nhưng chưa có layout hợp đồng dữ liệu và ví dụ query.

**Base:** layout 18 cho hai cột hoặc layout 4 nếu cần vùng cao hơn. Bản composition đề xuất: cột trái `(0.7874,1.45,3.95,3.55)`, phải `(5.1374,1.45,4.0752,3.55)`, gutter 0.40. Trái là input schema native table tối đa 4 hàng; phải là tối đa 3 query, mỗi query có tên và định nghĩa một dòng; output expectation một dòng ở đáy vùng phải.

**Typography:** heading 20 pt Prata; body 16 pt Roboto; identifier 14–16 pt Roboto. Không dùng font monospace mới. Không đưa code parser vào đây; các định nghĩa thực tế chỉ được điền khi có nguồn nội dung ở Phase 2.

## P5 — Technical comparison / summary

**Gap:** slide 8 có hai nhóm giải thích, slide 22/28 có bảng; chưa có so sánh thuật toán theo cùng điều kiện.

**Base:** layout 4 hoặc 18. Hai heading ở `(0.7874,1.45,3.95,0.45)` và `(5.1374,1.45,4.0752,0.45)`. Bảng so sánh native toàn chiều ngang `(0.7874,2.05,8.4252,2.45)`, tối đa 4 tiêu chí × 3 cột (tiêu chí/hướng A/hướng B). Kết luận một dòng `(0.7874,4.70,8.4252,0.45)`, Roboto 16 pt bold nếu cần.

**Giới hạn:** không chèn big-number thiếu bằng chứng; không vẽ thanh hiệu năng từ ước đoán. Complexity và điều kiện áp dụng phải có nội dung đã kiểm chứng. Summary chỉ giữ 3–4 ý khi không có tiêu chí đối chiếu tương ứng.

## Thứ tự ưu tiên và lựa chọn cần review

Ưu tiên P1 và P2 vì template hiện chưa đủ cho cây gia phả và trạng thái thuật toán. P3/P4 giúp tránh nhồi chữ vào hai cột nhỏ. P5 có thể tái dùng nhiều nhất từ slide 8/22/28. Chấp thuận các composition không đồng nghĩa cho phép sửa master: nếu muốn thêm layout vào master ở phase tiếp theo phải có yêu cầu riêng.
