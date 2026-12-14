# FamilyGraph — HTML offline · 49 slide

Mở `gia-pha/index.html` bằng Chrome hoặc Edge. Deck dùng các ID ổn định; phần DFS có bài giải thích, mô phỏng hai chế độ và các phần lập luận riêng.

Năm slide đầu dùng gia phả với chân dung SVG và quan hệ bằng lời. Slide đầu tự chạy khoảng tám giây; Space dừng/tiếp tục, R phát lại. Dock được ẩn hoàn toàn khi đóng: dùng H để mở/đóng. Trên slide có mô phỏng, ↑/↓ đổi bước; ←/→ luôn chuyển slide.

Nguồn phần mở đầu: `author-opening.cjs`, `opening.js`, `styles/opening.css`. `author-consolidated.cjs` gọi author này khi tái sinh deck để giữ nội dung mới. Đồ thị kỹ thuật bắt đầu sau divider slide 6.

## Mạch slide

| Vị trí | ID | Vai trò |
|---|---|---|
| 1–5 | Các slide problem/query | Nhu cầu, dữ liệu và hai truy vấn |
| 6 | chapter-graph-model | Divider: từ quan hệ sang mô hình đồ thị |
| 7–14 | fg-model … fg-ready | Đồ thị gia phả, chiều cạnh, DAG và adjacency |
| 15 | chapter-input-validation | Divider: từ văn bản sang model đã kiểm chứng |
| 16–18 | Input pipeline | Tổng quan Parse → Validate → Normalize, các bước kiểm tra và giới tính phụ huynh |
| 19 | chapter-cycle-detection | Chuyển phần: DFS phát hiện chu trình |
| 20 | dfs-three-states | Thuật toán DFS bằng lời, ba trạng thái và vòng ngoài |
| 21 | dfs-trace-cycle | Mô phỏng A–I, cạnh đang xét và witness D–F–G–D |
| 22 | dfs-cycle-witness | Pop trên bản sao stack, đối chiếu activePath/activeIndexes |
| 23 | dfs-complexity | Chứng minh O(|V| + |E|) và bộ nhớ |
| 24 | chapter-kahn | Chuyển phần: thứ tự cha/mẹ trước con |
| 25 | kahn-motivation | Đồ thị rải tự do chuyển về bố cục theo tầng |
| 26 | topo-definition | Định nghĩa, mục đích và các thứ tự topo hợp lệ |
| 27 | kahn-preparation | indeg, FIFO và điều kiện sẵn sàng |
| 28 | kahn-explainer | Vòng lặp Kahn bằng lời |
| 29 | kahn-trace | 40 sự kiện đồng bộ graph, bảng indeg, Q, topoOrder |
| 30 | kahn-complexity | Chứng minh thời gian và bộ nhớ Kahn |
| 31 | chapter-family-tree | Chuyển phần: mức quan hệ và nhãn |
| 32 | family-pipeline-overview | Topo → DP tính mức → nhãn → hiển thị |
| 33 | family-builder-method | Khởi tạo, quét topo và hợp tập mức; ví dụ P05 |
| 34 | family-dp-order | Hai chiều phụ thuộc, công thức và lý do đúng |
| 35 | family-builder-trace | DP qua bốn query; đồ thị theo tầng, dải topo, bảng mức |
| 36 | family-label-rules | Ma trận level × gender và greatDegree |
| 37 | family-label-trace | Đổi tập mức thành nhiều nhãn |
| 38 | kahn-family-tree | Một người ở tầng xa nhất, giữ mọi nhãn/cạnh |
| 39 | chapter-relationship-bfs | Divider: tìm tổ tiên chung qua các đường bằng chứng |
| 40 | relationship-input-output | Hai ví dụ Input/Output trong phạm vi ba đời |
| 41 | relationship-path-idea | Hai đường từ P05 đến P02 trong một ô ancestorPaths |
| 42 | relationship-bfs-trace | Mô phỏng hai lượt BFS, cây tiền tố và bảng đường |
| 43 | relationship-intersection | Mô phỏng lấy giao hai tập ID |
| 44 | relationship-project-flow | Luồng RelationshipChecker dựng bằng chứng |
| 45 | relationship-common-evidence | Mọi đường thuộc phần giao và đồ thị bằng chứng |
| 46 | relationship-evidence-trace | Đối chiếu từng đường từ hai nguồn |
| 47 | relationship-path-count | Đếm số đường theo lớp |
| 48 | relationship-complexity | Độ phức tạp thời gian |
| 49 | relationship-memory | Bộ nhớ và giới hạn ba đời |

Phần Topo/Family Tree dùng fixture tám người, tám cạnh. Phần BFS dùng fixture riêng sáu người, bảy cạnh, truy vấn P05/P06 và ví dụ Q01–Q10 riêng biệt: Q09/Q10 chung cụ ở đời thứ tư nhưng không giao trong ba đời. BFS giữ năm đường theo thứ tự result; slide 46 trình bày ba cặp đường theo cùng tổ tiên chung (một cặp tới P01, hai cặp tới P02), rồi tổng hợp sáu người và bảy cạnh evidence. Các cặp chỉ phục vụ đối chiếu trực quan; output vẫn chứa năm `RelationshipPath` riêng.

## Visual và tương tác

- Phần nội dung dùng template `xhs-white-editorial`, theme `rainbow-gradient`, cùng font và component tokens của deck.
- Slide động cơ chuyển cùng một fixture từ bố trí rải tự do sang bố trí theo tầng; tất cả node hiển thị ID và giới tính.
- Slide giải thích nêu hành động và lý do theo bước; các ký hiệu `v`, `indeg(v)`, `Q`, `topoOrder`, `V`, `E` được giải nghĩa trước hoặc tại lần đầu dùng.
- Slide mô phỏng cập nhật đồ thị còn lại, bảng `indeg`, hàng đợi FIFO và `topoOrder` từ một snapshot duy nhất. Node đã xử lý rời graph; cạnh đi ra được xét và gỡ từng cạnh. Không có nền tầng ở đồ thị đang xử lý.
- Chương BFS mở bằng divider riêng; sơ đồ luồng project và lời giải thích thuật toán đứng trước trace. Các node nguồn ban đầu có màu phân biệt, node còn lại viền trung tính.
- Input/output đặt cạnh nhau một truy vấn có tổ tiên chung và một graph riêng không có tổ tiên chung. Slide evidence lần lượt làm nổi từng đường rồi tổng hợp đúng các cạnh evidence trong graph.
- Slide Family Tree giữ đủ người và cạnh. Các nhãn quan hệ nằm trong node, cạnh shortcut được vẽ riêng để tránh chồng chữ và mũi tên.
- Chuyển slide, Play/Pause, Previous/Next và Reset dùng chung dock; rời slide hoặc đặt lại sẽ dọn hiệu ứng. Reduced motion vẫn hiển thị đúng snapshot và kết quả.

## Điều khiển

- ← / →, Space, PageUp / PageDown: chuyển slide; Home / End: đầu/cuối; O: mục lục; F: toàn màn hình.
- Slide mô phỏng dùng một thanh điều khiển Phát/Dừng, Bước trước, Bước tiếp, Đặt lại và tốc độ.
- Link trực tiếp theo ID: `gia-pha/index.html?slide=kahn-trace`.
- Link các ID cũ được xử lý qua `slide-aliases.js`.

## Sửa và build

Mỗi slide nằm trong `slides/`; thứ tự nằm trong `slides-manifest.json`. Sau khi sửa nguồn, chạy từ thư mục `gia-pha`:

    node build.cjs

`build.cjs` ghép các fragment theo manifest. Không sửa `index.html` trực tiếp.

- `author-kahn.cjs`: tái tạo nguồn phần Kahn/Family Tree và manifest; chạy trước `build.cjs` khi sửa nguồn trong script này. Sửa riêng từng fragment rồi chỉ chạy `build.cjs` cũng được; chạy lại author sẽ ghi đè fragment Kahn.
- `family-slides.cjs`: nguồn nội dung sáu slide Family Tree, được author-kahn.cjs tích hợp.
- `family-view-data.js` / `family-view-section.js`: Builder minh họa phương án DP theo topo mới; Labeler giữ nguyên quy tắc. Java/contract chưa được chuyển sang DP.
- `dfs-slides.cjs` / `author-dfs.cjs`: nguồn ba slide giải thích DFS; giữ các ID nội dung cũ.
- `dfs-lessons.js`: ví dụ trạng thái, lập luận VISITED, pop trên bản sao và chi phí.
- `kahn-data.js`: fixture, mức quan hệ và snapshot Kahn dùng chung.
- `kahn-section.js`: render đồ thị, trace và family view; điều khiển mô phỏng.
- `styles/kahn.css`: bố cục, bảng indeg, queue, topoOrder và đồ thị phần Kahn.
- `input-flow.js`: các tình huống input minh họa; không thay thế Java parser tổng quát.
- `bfs-slides.cjs` / `author-bfs.cjs`: nguồn, thứ tự và HTML cho chương BFS; author-kahn giữ chương ở suffix khi tái sinh.
- `bfs-data.js` / `bfs-section.js`: trace BFS theo từng đường, graph người, cây tiền tố, giao ID và trace evidence.
- `dfs-data.js` / `dfs-trace.js`: fixture A–I và trace DFS.
- `section-v2.js`: renderer SVG, controller trạng thái và vòng đời animation.
- `presentation.js` / `motion.js`: graph renderer và chuyển động dùng chung.
- `assets/fx/`: module cục bộ của html-ppt, có nguồn và hash trong `asset-provenance.json`.

## Kiểm định

    node build.cjs
    node qa/verify-math-static.cjs
    node qa/verify-motion-coverage.cjs
    node qa/verify-dfs-refresh.cjs
    node qa/verify-bfs.cjs
    node qa/verify-topo-dp.cjs
    node qa/verify-family-view.cjs
    node qa/verify-kahn.cjs
    node qa/verify-kahn-playback.cjs
    node qa/verify-consolidated.cjs
    node qa/verify.cjs
    node qa/verify-motion.cjs

Báo cáo nằm trong `qa/`; ảnh Kahn ở `qa/redesign-renders/`, ảnh hồi quy ở `qa/consolidated-renders/` và `qa/renders/`. `verify-kahn.cjs` kiểm tra cả trạng thái và giữa chuyển động, Pause/Resume, Reset, rời slide, offline và ba viewport 1920×1080, 1440×900, 1366×768. Kết quả ở đây là kiểm định HTML/mô phỏng trình duyệt, không phải kết quả chạy Java backend. `docs/contracts/` ở thư mục cha chỉ là nguồn đối chiếu, không phải dependency của deck offline.

Motion bổ sung kiểm tra node/cạnh/thẻ nào chưa có hiệu ứng trước khi áp pop, path draw hoặc reveal. Chuyển động đã có được giữ nguyên; reduced motion giữ trạng thái đầy đủ. DFS mô phỏng cũ hiện ở slide 22, vẫn dùng ID dfs-trace-cycle. Các ID dfs-cycle-witness và dfs-complexity đã được khôi phục thành slide riêng.

Công thức được chuẩn hóa qua `math-content.js` và KaTeX offline. Bảng trace chỉ reveal khi vào slide; chuyển bước cập nhật số liệu và highlight, không pop lại bảng.

## DP tính relationLevels

- Hậu duệ quét topo thuận, truyền mỗi mức trừ 1 tới con. Tổ tiên quét topo ngược, truyền mỗi mức cộng 1 tới cha/mẹ.
- Mỗi đỉnh được xét một lần trong mỗi lượt; tập mức đã nhận đủ từ mọi đỉnh phụ thuộc trước khi truyền tiếp. Không lấy riêng min/max.
- BOTH có hai bảng DP độc lập rồi hợp kết quả. Chỉ truyền mức khi độ xa còn nhỏ hơn giới hạn số cạnh.
- Đồ thị ở slide tính mức được bố trí sẵn theo hàng R1–R4 để đọc cạnh; đây không phải tầng relationLevels hay output query.
- Xem kế hoạch/cơ chế tại `../docs/family-tree-section.md`, báo cáo tại `qa/topo-dp-report.json`.

## Chương BFS trên đường đi

`bfs-slides.cjs` và `author-bfs.cjs` quản lý nội dung chương; `bfs-data.js` sinh trace và result theo contract; `bfs-section.js` dựng graph/cây/map và dùng lại controller/dock hiện có. Chạy author-kahn.cjs, author-bfs.cjs rồi build.cjs khi tái sinh. Generator Kahn giữ chương BFS ở suffix.

Fixture riêng của chương có sáu người/bảy cạnh, query P05/P06; P02 xuất hiện qua hai route của P05. Cây hiển thị trạng thái đường, graph vẫn có một node/người. Bảng/map chỉ reveal khi vào slide, không phát lại hiệu ứng sau mỗi bước. Không có confetti cho kết quả quan hệ.

Báo cáo và ảnh: `qa/bfs-report.json`, `qa/bfs-renders/`. Cơ chế, ranh giới source và bàn giao: `../docs/bfs-section.md`. Mô phỏng không gọi Java; gender guard trong Java hiện tại không được biến thành yêu cầu nghiệp vụ.
