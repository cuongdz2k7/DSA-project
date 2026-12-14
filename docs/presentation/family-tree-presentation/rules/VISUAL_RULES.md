# VISUAL_RULES — v1.1

Căn cứ: yêu cầu Phase 2 đã phê duyệt ngày22/10/2026. Identity: **Technical Editorial Minimalism** kế thừa template. Nội dung dưới đây chuẩn hóa hướng đã được duyệt, không chấp thuận các đề xuất khác từ Phase 1.

## Graph / family tree

| ID | Quy tắc bắt buộc |
|---|---|
| V-G01 | Node chính là **circle native**, width=height; không dùng card/rect/rounded-rect thay node |
| V-G02 | Fill phẳng, viền sắc; không shadow, gradient, glow hoặc3D cho graph node/edge |
| V-G03 | Node có hai dòng native text, căn giữa ngang/dọc: dòng 1 Person ID in đậm và nổi bật; dòng 2 Gender nhỏ hơn ID, dùng MALE/FEMALE/UNK. Cả hai dòng dùng Roboto và nằm hoàn toàn trong circle. Đo từng dòng bằng font/weight thực, tính cả line spacing và padding để padded text rectangle nằm trong circle; không dùng đường kính cố định cho mọi label |
| V-G04 | Label không được tràn. Dùng ID ngắn khi label dài; key/notes phải ánh xạ ID với tên đầy đủ. Không bỏ tên hay gán ID khác để làm đẹp |
| V-G05 | Edge là connector native; lưu đúng endpoint ID và hướng theo dữ liệu fixture/đặc tả. Điểm nối nằm trên boundary, không vẽ qua text; nhãn hoặc legend giải thích hướng |
| V-G06 | Không bỏ/đổi quan hệ, tạo node trùng hoặc suy generation policy chỉ để bố cục đẹp. Đồ thị nhiều đường phải giữ toàn bộ quan hệ theo nguồn |
| V-G07 | Màu trạng thái dùng đúng token D-C05…D-C10; neutral stroke5F6980. Ngữ nghĩa do dữ liệu xác định, không do lựa chọn màu thuận mắt |
| V-G08 | Không dùng màu để phân biệt giới tính. UNKNOWN trong source vẫn là UNKNOWN; UNK chỉ là display label. Không thay đổi Person ID hoặc gender dữ liệu để vừa hình |
| V-G09 | Circle, hai dòng text và connector phải là native editable PowerPoint objects. Không rasterize graph; connector phải giữ reference tới đúng node endpoints khi công cụ hỗ trợ |

## Cập nhật Node Specification và phạm vi ngoại lệ typography

Người dùng yêu cầu node hai dòng trong nhiệm vụ BUILD FIRST POWERPOINT PROTOTYPE — FAMILY GRAPH MODELING và đã xác nhận trực tiếp **ID Roboto Bold14pt / Gender Roboto Regular12pt**. Áp dụng ngoại lệ14pt cho dòng ID của node trong `output/prototypes/family-graph-v1/`; gender và body không xuống dưới12pt. Không thay font/size các vai trò khác hoặc viết lại DESIGN_RULES/EDITING_RULES.

Ngoại lệ có lý do: tạo hierarchy hai dòng mà vẫn giữ gender ở mức12pt đã duyệt; cần circle lớn hơn theo measurement, không shrink-to-fit. Record phạm vi/đối tượng/lý do/phê duyệt theo E-P04 được lưu tại [node-specification.json](../output/prototypes/family-graph-v1/node-specification.json). Proof Phase 2 cũ là bằng chứng lịch sử trước thay đổi này, không được dùng để khẳng định node hai dòng đã được kiểm chứng.

Người dùng sau đó yêu cầu dựng hoàn chỉnh toàn bộ Family Graph Modeling và giữ nguyên cấu trúc node mới. Vì vậy cùng ID Bold14pt/Gender Regular12pt được áp dụng cho bản section N1–N9 tại `output/sections/family-graph-modeling-v1/`; không thay đổi typography đã chốt. Record phạm vi tương ứng nằm trong [node-specification.json của section](../output/sections/family-graph-modeling-v1/node-specification.json).

Proof dùng cạnh cha/mẹ→con cho family fixture và cạnh có hướng theo adjacency cho trace fixture. Đây là định nghĩa của fixture, không tự áp quy ước mới lên dữ liệu/Java implementation chưa kiểm tra. Quan hệ đời thực hoặc thuật toán khác phải được đối chiếu với nguồn tương ứng.

## Algorithm trace

**V-A01:** Graph kết hợp state table nhỏ gọn. Roboto12pt cho node/trace; pseudocode Consolas14pt. Không dùng ngoại lệ14pt cho graph/trace khi chưa có phê duyệt cụ thể.

**V-A02:** Bước hiện tại được chỉ rõ bằng heading/label và trạng thái Active tương ứng. State table chỉ highlight phần đang xét, không tô nhiều màu trang trí cả bảng. Màu trong graph và bảng phải cùng ngữ nghĩa.

**V-A03:** Với cùng graph, node có cùng ID giữ nguyên tọa độ giữa các bước nếu chính dữ liệu không đổi. Không re-layout chỉ vì Active thay đổi. Mọi thay đổi structure phải được giải thích bằng dữ liệu/thuật toán.

**V-A04:** Giữ đúng thứ tự và dữ liệu state/queue/parent của trace. Các fixture proof là dữ liệu tổng hợp, không được gọi là benchmark, execution trace hoặc kết quả kiểm thử của ứng dụng Java.

## Tables

**V-T01:** Native PowerPoint table, compact, padding theo chữ; ưu tiên horizontal rules. Header nhẹ (soft surface), chữ đen rõ; không ép hàng cao để lấp canvas.

**V-T02:** Table thường dùng base palette. State table có thể highlight hàng/cell hiện tại bằng Active đúng nghĩa; đây là semantic highlight có mục tiêu, không là quyền dùng bảng rainbow.

**V-T03:** Giữ đủ hàng/cột/label/giá trị/đơn vị theo nguồn. Không đổi số liệu để làm biểu đồ cân đối. Nếu vượt vùng, đổi bố cục hoặc tách; không giảm font.

## Charts

**V-C01:** Neutral first, emphasis second. Màu trung tính dùng từ base palette; semantic colors chỉ dùng khi category/đối tượng thực sự có trạng thái đó. Không rainbow.

**V-C02:** Không chart3D, shadow hoặc gradient dữ liệu. Label và axes dùng Roboto theo template; dữ liệu phải chỉnh sửa được, ưu tiên native chart/shapes.

**V-C03:** Chart và table tương ứng phải cùng categories, values, precision và đơn vị. Fixture chart chỉ chứng minh khả năng chỉnh sửa/hiển thị; không đưa ra kết luận hiệu năng thực nghiệm.

## Rendering và giới hạn kiểm chứng

**V-Q01:** Kiểm tra từng slide render ở kích thước đọc được: tiếng Việt, contrast, overflow, containment circle, routing, mật độ và template match. Sau sửa phải render lại slide bị ảnh hưởng.

**V-Q02:** Phân biệt OOXML/static checks, render-engine review và application test. Font-family tag không chứng minh glyph render đúng. Native OOXML không chứng minh thao tác kéo node/save/reopen trong PowerPoint hoạt động hoàn hảo.

Chưa có animation policy toàn project được phê duyệt. Proof dùng hai frame tĩnh để kiểm tra stable coordinates; không suy ra rằng mọi bài sau phải cấm hoặc bắt buộc animation. Decorative pictures gốc kế thừa từ template được giữ làm tham chiếu; prohibition gradient/shadow áp vào graph/data mới, không viết lại file nguồn.

## Phạm vi bản dựng G1–G4 đã duyệt

Người dùng phê duyệt G1–G4 mới nhất và ủy quyền Specs → Build → Render → QA không dừng trung gian. Giữ nguyên ngoại lệ node ID Roboto Bold14pt / Gender Regular12pt cho bản v2; không thay đổi thông số hoặc ngữ nghĩa màu. Record: [node-specification.json v2](../output/sections/family-graph-modeling-v2/node-specification.json).
