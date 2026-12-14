# Input pipeline và DFS — bản 22 slide

Ngày 2026-10-23. Giữ nguyên nguồn 13 slide đầu; thêm ba slide chuyển chương và sáu slide nội dung mới/được hợp nhất. Hash SHA-256 của 13 file nguồn được lưu ở `gia-pha/qa/preserved-13.json` và được kiểm tra khi nghiệm thu.

## Cấu trúc deck

| Slide | ID | Vai trò |
|---:|---|---|
| 1–5 | Các slide problem/query | Nhu cầu, dữ liệu và hai truy vấn |
| 6 | `chapter-graph-model` | Divider: từ quan hệ sang mô hình đồ thị |
| 7–14 | `fg-model` … `fg-ready` | Mô hình, chiều cạnh, DAG, cây và adjacency |
| 15 | `chapter-input-validation` | Divider: từ văn bản sang model đã kiểm chứng |
| 16 | `input-pipeline-overview` | Parse → Validate → Normalize và nhánh lỗi |
| 17 | `input-parse-structure` | Ví dụ đi qua chín gate và bốn tình huống |
| 18 | `input-parent-gender-validation` | Kiểm tra giới tính theo từng người con |
| 19 | `input-normalize-model` | Chuyển token, kiểu và model sang đầu ra chính thức |
| 20 | `chapter-cycle-detection` | Divider: DFS theo đường đệ quy |
| 21 | `dfs-three-states` | Ba trạng thái, giả mã, invariant, lập luận đúng và chi phí |
| 22 | `dfs-trace-cycle` | Một sân khấu tương tác cho đồ thị có chu trình và biến thể DAG |

Giữ ID các slide nội dung đã tồn tại. ID cũ của slide bị gộp có alias trong `gia-pha/slide-aliases.js` để liên kết cũ mở được slide thay thế.

## Pipeline minh họa

Dùng ví dụ ba người trong hợp đồng input: P01 MALE, P02 FEMALE, P03 UNKNOWN; cạnh P01/P02 → P03; query `FAMILY_TREE P03 2 ANCESTORS`.

Bốn tình huống định trước: hợp lệ; thiếu ngoặc kép đóng trong tên; parentId P99; P02 đổi thành MALE. Mỗi lỗi chỉ đổi dữ liệu liên quan và dừng tại gate đầu tiên. Thứ tự Validate: counts → duplicate IDs → gender token → known IDs → duplicate edges → self-parent → cycle → parent genders → query. Mô phỏng slide không thay thế parser/validator Java tổng quát.

## DFS

- Graph gốc có 9 đỉnh, 11 cạnh; adjacency theo thứ tự input: A:[B,C,D], B:[E], C:[B,I], D:[F], E:[H], F:[E,G], G:[D], H:[], I:[].
- Biến thể DAG bỏ đúng cạnh G → D, giữ nguyên vị trí và các cạnh khác.
- Thứ tự khám phá: A, B, E, H, C, I, D, F, G. C → B và F → E đi tới đỉnh VISITED nên không tạo chu trình.
- G → D gặp D đang VISITING. Đường hoạt động cắt từ D tạo `[D,F,G,D]`; A không thuộc chu trình. Kết quả dừng sớm với `DIRECTED_CYCLE`, không Normalize.
- Biến thể DAG chỉ kết luận vượt qua kiểm tra chu trình sau khi duyệt hết các thành phần; các validation khác vẫn còn hiệu lực.
- Thời gian DFS O(V+E); bộ nhớ trạng thái/đường/call stack O(V). Detector dựng thêm adjacency O(V+E); đệ quy sâu có thể tràn stack.

## Visual và vòng đời

- Template/theme: `xhs-white-editorial` / `rainbow-gradient`; divider có SVG motif chuyển động và mỗi slide nội dung dùng reveal/path/pop phù hợp với mục tiêu giải thích.
- Mọi node đều ghi ID và giới tính. Fixture trừu tượng A–I dùng `UNKNOWN`, không suy diễn giới tính.
- Marker lớn hơn; nhãn trạng thái node chuyển thành callout cạnh node để không đè lên cạnh.
- DFS visit phóng/thu tại tâm node cố định. VISITED/pass dùng xanh lá; chu trình/lỗi dùng đỏ; trạng thái đang xét dùng cam/tím.
- Đổi tình huống, Reset hoặc rời slide sẽ hủy animation, timer và particle. Reduced motion giữ đủ chữ, màu và kết quả.
- Trace là nguồn trạng thái duy nhất cho graph, stack, bảng trạng thái và giải thích.

## Tác giả và kiểm định

Từ `gia-pha/`, sau khi sửa nguồn slide, chạy:

```text
node author-consolidated.cjs
node build.cjs
node qa/verify-consolidated.cjs
node qa/verify.cjs
node qa/verify-motion.cjs
```

Generator giữ source 13 slide đầu và manifest 22 slide; không sửa trực tiếp `index.html`. Kết quả gần nhất: consolidated 170 kiểm tra, không lỗi bố cục; hồi quy 86 assertion/55 trạng thái trên 22 slide; motion 23 kiểm tra trên 13 slide gốc. 58 ảnh/trạng thái consolidated gồm 1920×1080 cho toàn deck và viewport 1440×900, 1366×768 cho phần mới. Xem `gia-pha/qa/RESULTS.md` và các JSON/PNG trong `gia-pha/qa/`.

Đây là mô phỏng trình duyệt; Java không được build hoặc thực thi. Hình `docs/references/dfs-graph.png` không có trong project, nên fixture được đối chiếu với danh sách cạnh đã nêu trong yêu cầu, không tuyên bố xác minh từ ảnh đó.
