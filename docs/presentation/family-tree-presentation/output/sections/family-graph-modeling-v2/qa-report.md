# QA — Family Graph Modeling v2

**Kết quả: PASS, kèm giới hạn công bố bên dưới. Gate: G6 — Delivery Review.** Agent đã kiểm tra sản phẩm theo ủy quyền; chưa gọi đây là người dùng đã duyệt bản dựng.

## Sản phẩm và phạm vi

- [presentation.pptx](presentation.pptx): 15 slide, 6 CONTENT / 8 HYBRID / 1 VISUALIZATION; [preview](preview.png), [15 ảnh render](renders/), [danh sách slide](slide-list.md).
- Specs/G4 chính thức: [section artifacts](../../../content/sections/family-graph-modeling/SLIDE_SPECS.md). G4 quyết định nội dung/vai trò; G3 hướng dẫn visual. Không tạo slide từ từng highlight, không có cover hoặc nội dung section khác.
- Motivation → Problem Statement → Input/Output → Graph Modeling → ứng dụng → DAG/tree → adjacency/reverse index → bộ nhớ.
- Query2: kiểm tra hôn nhân cận huyết theo tiêu chí tổ tiên chung trong ba đời của project. Không chuyển thành kết luận pháp lý/y khoa tổng quát.
- SHA256: `0e58a3d53f7462720af0a8bab7f7f2049d43ada30bf5fd5ff349fe103d3b4199`. Renders xuất từ đúng PPTX final, không từ mockup.

## Coverage và chất lượng truyền đạt

- [Pre-build coverage](content-coverage.prebuild.json): PASS trước authoring; tái kiểm tra sau sửa geometry.
- [Post-build coverage](content-coverage.postbuild.json): PASS trên text thực tế trong slide XML, không dùng notes để bù thiếu kiến thức; đủ16đơn vị kiến thức, 60đối chiếu message/core/reason/conclusion và các text block. Agent review định tính bổ sung vì hiện diện text không tự chứng minh chất lượng lập luận.
- Motivation có tiêu chí riêng: hai nhu cầu thực tế giả định, khó khăn ở nối quan hệ, lý do cần kết hợp đúng/phạm vi/căn cứ; xuất hiện trước IDs/graph.
- Problem Statement có tiêu chí riêng: cả hai mục tiêu nghiệp vụ và kết quả khác nhau được nêu trước model. Input/Output có phạm vi/tiêu chí; không đánh đồng tìm tổ tiên chung với mục tiêu nghiệp vụ cuối.
- CONTENT/HYBRID có giải thích nhìn thấy được. Phương pháp thay đổi theo định nghĩa, cơ chế nối records, so sánh, lập luận chu trình tổng quát và đếm đóng góp mỗi cạnh. Không layout bốn ô cố định. Không dùng trace thành công thay chứng minh.

## Kiểm tra kỹ thuật và visual

| Kiểm tra | Kết quả |
|---|---|
| Agent Slides preflight / schema dry-run / QA | PASS; preflight báo thiếu soffice tùy chọn, render dùng ArtifactTool |
| Native package/dữ liệu/geometry/coverage checks | 3439 kiểm tra, 0 lỗi |
| Finalizer package và layout | 0 finding, 0 warning ở final r3 |
| Text fit với font thực tế | 271 kiểm tra, 0 lỗi; không shrink font |
| Editable evidence | 42 circle nodes, 36 attached directed connectors, 6 native tables; toàn bộ text native, 0 slide-owned image |
| Node | Hai dòng Roboto ID14bold/Gender12; UNKNOWN→UNK chỉ display; padding đo thực tế; đường tròn không cố định một kích thước |
| Fixture/continuity | A–F, năm cạnh đúng; F giữ lại; node cùng tọa độ/EMU xuyên mọi graph |
| Counterexample | Chỉ slide10 thêm E→A, ghi rõ giả định; slide11 khôi phục năm cạnh gốc |
| Query evidence | Gia phả E: E,C,A,B và ba cạnh. E/D: A/B, bốn đường đi lên đúng cạnh; kết luận trong phạm vi project |
| children/parents | Hai bảng đủ A–F, mỗi bảng5mục quan hệ; arrow parent→child không đảo |
| Template | Master/layout/theme byte-identical base; template nguồn và toàn bộ1.868file baseline bảo toàn |
| Review visual | Đã xem từng slide; sửa khoảng cách dưới bảng6/14 rồi render lại; [chi tiết](visual-review.json) |

## Cảnh báo được giữ và giải thích

[Lint gốc](lint.json) có10warning, không phải10lỗi bắt buộc và không bị tắt trong profile:

- 7 `SHAPE_OVERLAP` trên các trang graph6,8,9,10,11,13,14: hộp bao connector chéo giao nhau; slide10 còn hộp bao E→A. [Đối chiếu từng cặp](lint-review.json). Nét thật không xuyên node không liên quan; endpoints/ports/direction được kiểm tra riêng; giao cắt không là junction. Không có text bị che trong render.
- 3 `VISUAL_IMBALANCE_RISK` trên CONTENT1,4,7: trọng lượng tập trung theo thứ tự đọc của bố cục chữ editorial. Review render xác nhận hierarchy rõ; không thêm hình trang trí để đổi điểm heuristic.
- ArtifactTool báo metadata EOT của font nhúng template (Roboto/Open Sans name/subfamily/weight mismatch). Font policy trên text slide chỉ thấy Prata/Roboto; đã kiểm tra glyph tiếng Việt trong render engine. Giữ nguyên nguồn template; chưa xác nhận cách PowerPoint xử lý metadata đó.

## Giới hạn kiểm chứng

- Máy không có ProgID `PowerPoint.Application`, không có soffice. Render bằng ArtifactTool từ file đã export/reimport. **Chưa mở, sửa, lưu hoặc mở lại trong Microsoft PowerPoint**; cần người dùng kiểm tra tương tác thực tế.
- Ví dụ và kết quả được kiểm tra toán học trên fixture/contract, không chạy Java để tạo output. Không gọi minh họa là trace runtime.
- Đối chiếu source tĩnh: `FamilyGraph.java:5–10` giữ lists; `FamilyTreeBuilder.java:35–47` dựng maps chứa edge objects; bảng ID trên slide là biểu diễn giải thích. `RelationshipChecker.java:37` có nhánh trả sớm khi cùng gender. Theo quyết định phạm vi đã thống nhất, không đưa điều kiện implementation đó thành định nghĩa modeling, không sửa source, không khẳng định tương đương runtime.
- Nguồn lý thuyết: [Princeton Directed Graphs](https://algs4.cs.princeton.edu/42digraph/), [Digraph API](https://algs4.cs.princeton.edu/code/javadoc/edu/princeton/cs/algs4/Digraph.html). Sources nằm trong notes của từng slide liên quan; kiến thức cốt lõi vẫn nằm trên slide.

## Đã sửa trong Build → Render → QA → Fix

R1: cảnh báo native-table bottom ở6/14. R2: đã sửa khoảng cách bằng geometry, không giảm font. QA bổ sung phát hiện tên shape footer trùng nhãn ví dụ ở15. R3: đổi tên shape theo semantic role, render lại đủ15; package/content checks đều PASS, không đổi dữ liệu hoặc nội dung.

## Điểm dừng

Review nội dung, trải nghiệm trình chiếu và thao tác native objects trong PowerPoint. Dừng tại G6; không tự phát triển phần tiếp theo. V1, prototype, final toàn bài và template không bị ghi đè.
