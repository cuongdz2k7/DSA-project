# CONTENT_PLAN — Global Outline đề xuất

**Trạng thái: chờ người dùng review và phê duyệt Global Outline.** CONTENT_RULES C01–C08 đã duyệt; dàn ý dưới đây là đề xuất mới. Chưa có section PLAN hoặc slide specs được duyệt. Không ấn định số slide và không tạo PowerPoint.

## 1. Mục tiêu tổng thể

Giải thích cách chuyển dữ liệu cha/mẹ–con thành mô hình tính toán, dùng thuật toán để trả lời hai loại truy vấn và đánh giá kết quả dựa trên contract cùng bằng chứng có giới hạn rõ ràng.

**Giả định để thảo luận:** bài báo cáo học thuật về cấu trúc dữ liệu và thuật toán trong project Java; người nghe biết lập trình cơ bản nhưng chưa biết quy ước riêng của project. Đây là giả định cần review, chưa phải thông tin người dùng xác nhận. Thời lượng chưa xác định; chưa phân bổ thời gian hoặc số slide.

**Thông điệp đề xuất:** Kết quả gia phả cần đúng phạm vi truy vấn, giữ đầy đủ quan hệ và có dữ liệu để kiểm tra lời giải.

## 2. Global Outline

| ID | Phần chính đề xuất | Câu hỏi dẫn dắt | Mục tiêu người nghe đạt được | Vai trò trong lập luận |
|---|---|---|---|---|
| S01 | Bài toán và kết quả cần trả lời | Có dữ liệu gia đình rồi, cần máy tính giúp trả lời điều gì? | Hiểu nhu cầu dựng gia phả theo phạm vi và kiểm tra tổ tiên chung kèm bằng chứng; nhận biết giới hạn bài toán. | Tạo lý do để quan tâm trước khi giới thiệu thuật toán. |
| S02 | Mô hình dữ liệu và hợp đồng truy vấn | Biểu diễn người, quan hệ và “số đời” thế nào để không hiểu sai? | Hiểu chiều cạnh cha/mẹ→con, vì sao mô hình hợp lệ là DAG nhưng không nhất thiết là cây; hiểu hai query cùng ý nghĩa output. | Chuyển câu hỏi nghiệp vụ thành bài toán tính toán có định nghĩa rõ ràng. |
| S03 | Bảo đảm đầu vào trước khi chạy thuật toán | Những điều kiện nào phải đúng để kết quả có ý nghĩa? | Hiểu ranh giới parse–validate–normalize và vai trò phát hiện chu trình có hướng bằng DFS; phân biệt lỗi cú pháp với lỗi dữ liệu. | Thiết lập tiền điều kiện cho hai nhánh giải bài toán. |
| S04 | Dựng gia phả trong phạm vi truy vấn | Làm sao chọn đúng người, giữ đúng quan hệ và gắn nhãn so với target? | Hiểu vai trò của Kahn, duyệt có giới hạn và gắn nhãn; nhận biết một người có thể có nhiều mức quan hệ. | Trả lời chức năng thứ nhất bằng chuỗi xử lý có đầu ra kiểm tra được. |
| S05 | Tìm tổ tiên chung và đường chứng minh | Làm sao kết luận hai người có liên hệ trong phạm vi ba đời được ghi nhận? | Hiểu duyệt ngược bằng queue, giao tập tổ tiên và giữ các đường chứng minh trong giới hạn; hiểu giới hạn của kết luận. | Trả lời chức năng thứ hai, phân biệt mục tiêu với dựng gia phả. |
| S06 | Đánh giá thuật toán và mức độ đáp ứng | Có căn cứ gì để tin kết quả, và triển khai còn giới hạn nào? | Đối chiếu yêu cầu với triển khai, bằng chứng kiểm thử và chi phí từng module; phân biệt phân tích lý thuyết với số đo thực nghiệm. | Kiểm tra các lời giải và xác định phạm vi kết luận có thể bảo vệ. |
| S07 | Tổng kết và hướng hoàn thiện | Những lựa chọn nào quyết định tính đúng, phần nào cần hoàn thiện tiếp? | Kết nối hai chức năng, vai trò mô hình/validation/thuật toán và các ưu tiên xuất phát từ bằng chứng. | Khép lại câu hỏi mở đầu, không đưa thêm chủ đề kỹ thuật mới. |

Các dòng trên chỉ xác định phạm vi tổng thể, mục tiêu và quan hệ giữa các phần. Chưa chọn fixture, viết trace, pseudocode, tiêu đề hoặc bố cục từng slide.

## 3. Luồng lập luận

**Nhu cầu → mô hình và contract → đầu vào đáng tin → hai nhánh thuật toán → bằng chứng và chi phí → kết luận.**

- S01→S02: muốn trả lời đúng phải thống nhất dữ liệu và ý nghĩa câu hỏi.
- S02→S03: contract cần được bảo đảm bằng kiểm tra đầu vào; DAG phải được xác nhận thay vì giả định từ hình vẽ.
- S03→S04: từ dữ liệu hợp lệ, tạo view gia phả theo target, hướng và số đời.
- S04→S05: xem gia phả một người và chứng minh liên hệ hai người cần đầu ra khác nhau dù dùng chung graph nền.
- S05→S06: hiểu cơ chế chưa đủ để khẳng định implementation đáp ứng mọi yêu cầu; cần đối chiếu và chỉ rõ giới hạn.
- S06→S07: tổng kết theo những gì có căn cứ, rồi xác định việc cần làm tiếp.

Đề xuất đặt lập luận tính đúng và chi phí cục bộ cạnh thuật toán khi phát triển section. S06 tổng hợp, đối chiếu; không lặp lại toàn bộ cơ chế hoặc trace.

## 4. Lý do chọn cấu trúc

Lấy hai chức năng làm trục giúp người nghe thấy mỗi thuật toán phục vụ nhu cầu nào, thay vì học DFS/BFS/Kahn thành các chương rời nhau. S03 dành chỗ cho DFS vì tính hợp lệ của graph là tiền điều kiện cho truy vấn.

Gộp mô hình và contract trong S02 để định nghĩa được dùng ngay ở phần thuật toán. Dành S06 cho đối chiếu vì test pass và đáp ứng đúng yêu cầu là hai kết luận khác nhau. Đây là lựa chọn tổ chức đề xuất, chưa được người dùng duyệt.

## 5. Căn cứ và giới hạn

### Nguồn đã đối chiếu để lập outline

- [Model contract](../../../contracts/model-contract.md): graph, query, phạm vi thế hệ, result.
- [Tổng thể hệ thống](../../../reports/00_system_overview.md): bối cảnh và ranh giới module; là tài liệu tham chiếu, không mặc định mọi phát biểu còn đúng khi phát triển section.
- [Kiểm thử và độ phức tạp](../../../reports/04_testing_and_complexity.md): bằng chứng lịch sử ngày 17/10/2026, không phải lượt chạy mới trong Phase 3.
- Source hiện tại: [DirectedCycleDetector](../../../../src/main/java/com/familygraph/input/DirectedCycleDetector.java), [TopologicalSorter](../../../../src/main/java/com/familygraph/familytree/TopologicalSorter.java), [FamilyTreeBuilder](../../../../src/main/java/com/familygraph/familytree/FamilyTreeBuilder.java), [RelationshipChecker](../../../../src/main/java/com/familygraph/relationship/RelationshipChecker.java).
- [CONTENT_RULES đã duyệt](../rules/CONTENT_RULES.md), [DESIGN_RULES](../rules/DESIGN_RULES.md), [VISUAL_RULES](../rules/VISUAL_RULES.md).

### Phân biệt căn cứ và đề xuất

- **Dữ liệu contract/source:** hai query; cạnh parent→child; Family Tree có hướng và số đời; Relationship giới hạn ba đời; source có DFS, Kahn, state (personId, level) và queue lưu path.
- **Suy luận phục vụ truyền đạt:** nên giải thích mô hình/contract trước cơ chế để giảm hiểu nhầm; phải phân biệt topoOrder với hàng thế hệ khi phát triển phần liên quan.
- **Đề xuất chờ duyệt:** bảy section, thứ tự, mục tiêu, thông điệp xuyên suốt và đối tượng giả định. Chưa đề xuất số slide.

### Điểm phải đối chiếu khi phát triển section

- topoOrder không định nghĩa tọa độ hoặc hàng thế hệ. Một node nhiều relationLevels vẫn là một người; cách hiển thị phải giữ đúng dữ liệu và Visual Rules.
- Source RelationshipChecker hiện có guard trả kết quả rỗng khi hai người cùng gender. Báo cáo cũ ghi nhận sai lệch với bài toán tổ tiên chung. Phải đối chiếu lại tại lúc lập section liên quan, phân biệt ý tưởng với hành vi implementation; không sửa Java trong công việc lập nội dung.
- Chưa chạy lại Java/test hoặc xác minh toàn bộ snapshot lịch sử ở bước này. Không dùng số liệu lịch sử như kết quả hiện tại hoặc benchmark.
- Không mở rộng sang hôn nhân, tư vấn pháp lý, di truyền học, graph database, lịch sử thuật toán hoặc kiến trúc web chi tiết. Không giả định đã có sản phẩm web hoàn chỉnh.

## 6. Tiến độ và cổng review

| Hạng mục | Trạng thái | Bước tiếp theo |
|---|---|---|
| CONTENT_RULES C01–C08 | Đã duyệt | Áp dụng trong lập kế hoạch |
| Global Outline | Đề xuất, chờ duyệt | Chờ phản hồi người dùng |
| S01–S07 | Chỉ có phạm vi trong outline chưa duyệt | Chưa tạo section PLAN |
| Slide specs | Chưa có | Chỉ lập sau khi PLAN tương ứng được duyệt |
| PowerPoint nội dung | Chưa tạo | Ngoài phạm vi Phase 3 |

Sau khi Global Outline được duyệt, chỉ lập PLAN cho section người dùng chỉ định. Không tự bắt đầu S01 hoặc section khác chỉ vì outline được duyệt.

## 7. Nội dung cần review

1. Trọng tâm hai chức năng và cách giải thích thuật toán trong bối cảnh sử dụng có phù hợp không?
2. Bảy section và thứ tự đề xuất có phù hợp không?
3. Đối tượng giả định có đúng không; có giới hạn thời lượng cần ghi nhận trước khi lập kế hoạch section không?

Gate này chỉ duyệt Global Outline, không duyệt ví dụ, số slide hoặc chi tiết section.
