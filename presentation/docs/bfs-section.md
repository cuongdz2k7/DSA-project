# BFS tìm tổ tiên chung: bàn giao chương HTML

## Phạm vi

Chương nối sau 40 slide cũ, giữ stable IDs và nội dung cũ. Chương BFS có 11 mục, slide 41–51. Template/theme/dock/motion tiếp tục dùng hợp đồng của presentation. Tất cả chỉnh sửa ở presentation; không sửa/chạy Java hoặc contract ngoài thư mục.

## Mạch nội dung

41 divider → 42 input/output (hai tab có/không có tổ tiên chung, mỗi tab có graph và output riêng) → 43 lý do BFS trên đường → 44 áp dụng project → 45 thuật toán bằng lời → 46 trace BFS từng nguồn → 47 giao ID và evidence → 48 ghép từng cặp đường cùng tổ tiên chung rồi tổng hợp evidence → 49 đếm đường → 50 thời gian → 51 bộ nhớ.

Graph chính của chương có P01/P03/P05 MALE và P02/P04/P06 FEMALE; cạnh theo thứ tự input: P01→P03, P02→P03, P01→P04, P02→P04, P03→P05, P04→P06, P02→P05. Query P05/P06 cho hai common IDs P01/P02, năm path và evidence sáu người/bảy cạnh. Slide 42 dùng hai tab chuyển qua lại: tab có tổ tiên chung P05/P06 và tab không có tổ tiên chung trong ba đời Q09/Q10, mỗi tab chiếm cùng sân khấu. Fixture riêng gồm 10 người, 10 cạnh, bốn hàng. Cạnh: Q01→Q03, Q02→Q03, Q01→Q05, Q02→Q05, Q03→Q07, Q04→Q07, Q05→Q08, Q06→Q08, Q07→Q09, Q08→Q10. Q09/Q10 không có giao trong hai cạnh; đối chứng ba cạnh tìm Q01/Q02, mỗi nguồn hai đường. Output ba đời giữ rỗng cả commonAncestorIds, paths, evidencePersons và evidenceEdges. Hàng cụ và bốn cạnh từ cụ được ghi rõ ngoài phạm vi, nét đứt; bước giải thích thứ tư không đưa chúng vào kết quả.

Các path result theo đúng nhóm common ID rồi source:

1. [P05,P03,P01]
2. [P06,P04,P01]
3. [P05,P02]
4. [P05,P03,P02]
5. [P06,P04,P02]

## Contract và source đã đối chiếu

Nguồn bên ngoài: model-contract.md, RelationshipChecker.java (đặc biệt findAncestorPaths), RelationshipPath.java, RelationshipResult.java và báo cáo 03_relationship_bfs.md. Đây là nguồn kiến thức, không phải dependency của deck offline.

Queue chứa RelationshipPath gồm sourceId, ancestorId, nodeIds; edgeCount bằng số ID trừ một. ancestorPaths là map ancestorId → list RelationshipPath đã poll. LinkedHashMap ghi key theo lần gặp; các list parent theo EDGE input chi phối thứ tự sinh đường. Result sort common IDs theo chuỗi, rồi lấy mọi path source1 và source2 tại từng ID. Evidence lấy hợp người/cạnh trên các path và lọc input theo thứ tự gốc.

Java hiện có guard trả sớm khi hai gender bằng nhau. Guard này khác contract tìm tổ tiên chung; mô phỏng chương bám nhánh BFS và không đưa guard thành tiêu chí nghiệp vụ. Fixture chính có hai nguồn khác gender. Các kiểm tra contract-level về direct ancestry/cùng gender không được diễn đạt là kết quả Java thực tế.

## Trạng thái trace

START → DEQUEUE → RECORD → CHECK/BOUND → EDGE → ENQUEUE → PATH_DONE; lặp và kết thúc RESULT. Snapshot bất biến chứa queue, current, ancestorPaths, created, processed, edge, next và lời giải thích.

- Map chỉ đổi tại RECORD; route mới ở ENQUEUE chưa nằm trong map.
- Path hai cạnh được ghi rồi dừng; không loại route thứ hai tới cùng endpoint.
- Khi poll [P05,P02], map P02 chỉ có route trực tiếp và [P05,P03,P02] vẫn chờ. Sau lượt poll sau, map P02 có đủ hai route.
- P05 sinh năm path, queue đạt đỉnh ba; P06 sinh bốn path, queue đạt đỉnh hai.

Graph giữ sáu người duy nhất, cạnh cha/mẹ → con. Cây tiền tố là cây trạng thái đường, cho phép nhiều node có cùng endpoint. Vị trí cả graph và cây được xác định trước toàn trace; các nhánh chưa sinh ẩn, không xếp lại hình khi chạy.

## Trace cặp đường bằng chứng

Slide `relationship-evidence-trace` dùng năm snapshot: chuẩn bị, ba cặp đường theo common ancestor và trạng thái tổng hợp cuối. Mỗi cặp ghép một path từ P05 với một path từ P06 có cùng endpoint:

1. P01: `[P05,P03,P01]` cùng `[P06,P04,P01]`.
2. P02: `[P05,P02]` cùng `[P06,P04,P02]`.
3. P02: `[P05,P03,P02]` cùng `[P06,P04,P02]`.

Mỗi bước highlight cả hai tuyến trên cùng graph: tuyến P05 màu xanh lam, tuyến P06 màu hồng, tổ tiên chung được nhấn tím. Các cạnh thật được vẽ lần lượt từ từng nguồn lên tổ tiên; mũi tên gốc trên FamilyGraph vẫn hướng cha/mẹ → con. Ở bước tổng hợp graph làm nổi hợp sáu người và bảy cạnh evidence gốc.

Các cặp này chỉ là cách trình bày để người xem đối chiếu hai bằng chứng cùng endpoint. `RelationshipResult.paths` vẫn giữ năm `RelationshipPath` riêng theo contract; không tạo một path mới bằng cách ghép hai chuỗi, cũng không thêm cạnh giả giữa các ID liên tiếp trong route.

## Motion và thao tác

Một owner dùng chung Lesson/dock quản lý effect, timer và hủy. SVG nhóm ngoài giữ translate, visual trong nhận pop. EDGE vẽ cạnh và chạy điểm sáng ngược lên cha/mẹ; ENQUEUE vẽ nhánh mới, pop node đường và chip queue. DEQUEUE chuyển chip từ đầu queue tới trạng thái đang xét. RECORD chỉ đổi map/highlight, không pop khung hoặc dòng. Các bảng và thẻ có entry effect; không replay theo mỗi snapshot. Chọn common ID highlight cả hai cây và hợp cạnh thật trên graph. Không dùng confetti.

Next/Previous tới snapshot xác định; Reset giữ nguồn đang chọn và trở về đầu; đổi nguồn dựng lại tree/map ở cursor 0; rời slide hủy chuyển động. Slide evidence trace dùng cùng dock Play/Pause, Next/Previous và Reset; các path được làm nổi từng bước. Reduced motion giữ đủ dữ liệu và màu/chữ.

## Phân tích chi phí

Với source \(s\),

\[
P_s=1+|\mathrm{Parents}(s)|+\sum_{p\in\mathrm{Parents}(s)}\deg^-(p)\le1+|E|.
\]

Source không có self edge và các parent khác nhau. Các nhóm cạnh dùng để mở rộng có người con khác nhau, nên mỗi edge được tính nhiều nhất một lần trong tổng này. Copy path có tối đa ba ID. Hai BFS có chi phí \(\mathcal{O}(1+|E|)\), toàn checker có thời gian \(\mathcal{O}(|V|+|E|+C\log(C+1))\) và bộ nhớ \(\mathcal{O}(|V|+|E|)\), với hash kỳ vọng hằng và ID dài bị chặn. Cận bảy route/source chỉ dùng khi giả sử mỗi người có tối đa hai parent. Contract cho phép nhiều UNKNOWN parent nên không suy số lớp cố định thành bộ nhớ hằng.

## Nguồn, tái sinh và kiểm định

bfs-slides.cjs → author-bfs.cjs → slides/*.html + manifest → build.cjs. bfs-data.js sinh dữ liệu; bfs-section.js render từ snapshot. author-kahn.cjs giữ suffix chương BFS và author-consolidated.cjs gọi author BFS khi có.

`node gia-pha/qa/verify-bfs.cjs` đối chiếu fixture, trạng thái map/queue, nhiều route bằng nhau/ngắn-dài, path 0, ngoài biên, không giao, thiếu dữ liệu và nhiều UNKNOWN parent. Kiểm tra nguồn cũ, mọi snapshot, chọn evidence, Pause, Reset, đổi nguồn và rời slide. Render ba viewport 1920×1080, 1440×900, 1366×768. Báo cáo/ảnh nằm trong gia-pha/qa/bfs-report.json và bfs-renders/.

Các kiểm định này là HTML/JavaScript và trình duyệt offline; không phải kết quả chạy Java.

## Màu nguồn và chế độ hai tab

Màu source 1 xanh lam, source 2 hồng lấy từ query: P05/P06 hoặc Q09/Q10. Renderer nhận fixture/query và tính tập chủ sở hữu cạnh từ sourceId của mọi path đang chọn, kể cả ALL. pathA/pathB vẫn tương thích. Cạnh có cả hai nguồn dùng nét xanh với lớp nét đứt hồng trên cùng hình học, một mũi tên và chú giải. Cây, node gốc, thẻ, map và queue dùng cùng màu; trạng thái hiện tại được đánh dấu bổ sung, không đổi màu nhận diện nguồn.

Tab related có hai snapshot; tab unrelated có ba snapshot. Dock chỉ điều khiển tab hiện tại. Đổi tab hủy tác vụ, reset cursor về 0; Reset giữ tab hiện tại. makeTrace/check có tham số maxGenerations tùy chọn mặc định 3; giá trị 4 chỉ phục vụ đối chứng dữ liệu ngoài phạm vi trong mô phỏng.
