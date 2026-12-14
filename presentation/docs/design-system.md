# Design system — FamilyGraph presentation

Đây là hợp đồng thị giác và tương tác bắt buộc cho toàn bộ deck trong `gia-pha/`. Đọc cùng `presentation-rules.md`: tài liệu này quyết định cách trình bày; tài liệu kia quyết định nội dung và quy ước đồ thị. Slide được tự do chọn bố cục/hiệu ứng theo mục đích, nhưng không được tự tạo theme, typography, control bar hay ngôn ngữ chuyển động tách khỏi deck.

## 1. Canvas và cấu trúc chung

- Canvas trình chiếu chuẩn 16:9, 1920 × 1080; các viewport nhỏ hơn phải giữ phân cấp, cỡ chữ và thao tác đọc được.
- Các slide nội dung dùng chung topbar (số/nhãn phần), cấp tiêu đề, lề, khoảng cách, footer và số slide. Mép trên canvas để trống. Divider được phép đổi cấu trúc, nhưng phải nhận ra cùng deck qua typography, màu, lề và footer.
- Chọn layout theo nội dung: giải thích, hybrid, mô phỏng, sơ đồ quy trình hoặc divider. Không buộc mọi slide dùng cùng một bố cục; tránh lặp một layout chỉ vì component thuận tiện.
- Mỗi slide có một điểm nhấn thị giác chính. Vùng phụ trợ có cấp độ nhẹ hơn và dẫn mắt về luận điểm.

## 2. Màu, chữ và component

- Dùng token của theme `rainbow-gradient` qua CSS variables; không gắn màu literal rải rác trong slide.
- Tím là nhấn/đang thao tác; xanh lam là cấu trúc hoặc thông tin phụ; hồng là kết quả/đối chiếu; cam là đường duyệt hiện tại; đỏ chỉ lỗi/chu trình; xanh lá chỉ pass/hoàn tất. Trạng thái luôn kèm chữ, biểu tượng hoặc kiểu nét, không dựa riêng vào màu.
- Các phần song song dùng nhóm thẻ có nền tint theo vai trò màu của deck. Mặc định không để toàn slide mới thành nền trắng và viền xám nếu phần đầu đang dùng thẻ màu. Tint phải đủ nhẹ để giữ tương phản chữ.
- Dùng chung cách thể hiện thẻ, panel, eyebrow/nhãn, chú thích, bảng, lựa chọn và nút. Cho phép biến thể như `primary`, `soft-purple`, `soft-blue`, `soft-pink`, `soft-green`, `soft-orange`; không viết component mới chỉ để đổi một slide sang visual language khác.
- Tiêu đề dùng cùng font, cỡ, độ đậm và khoảng cách với deck. Tiêu đề chính màu chữ; chỉ cụm từ nhấn dùng gradient tĩnh của theme. Không gradient cả câu ở một nhóm slide rồi tiêu đề đen/nhấn cục bộ ở nhóm khác.
- Nội dung nằm trong các vùng có ranh giới rõ: thẻ, panel, dải thông điệp hoặc khoảng trắng có chủ đích. Tránh khung lớn trống, đường phân cách mảnh làm toàn bộ ý ngang hàng, hoặc sơ đồ rộng nhưng chữ/chú thích quá bé.

## 3. Đồ thị và mô phỏng

- Đỉnh gia phả luôn có ID nổi bật và giới tính bên dưới; cạnh chỉ rõ chiều bằng đầu mũi tên dễ nhìn. Một người vẫn là một node dù có nhiều đường quan hệ.
- Cạnh nền phải đủ tương phản trên projector; nhãn cạnh đặt ngoài đường đi và không che mũi tên/node. Giữ layout node ổn định giữa các bước và các chế độ của cùng một fixture.
- Dùng trạng thái màu/viền đồng nhất giữa SVG, bảng trạng thái và nội dung: chưa khám phá trung tính; đang xét cam/tím; hoàn tất xanh; lỗi/chu trình đỏ. Khi đổi trạng thái, cập nhật đồng bộ mọi biểu diễn của cùng dữ liệu.

## 4. Motion grammar

- Animation được tự do sáng tạo, không giới hạn số lượng hay danh mục hiệu ứng. Mỗi hiệu ứng phải làm rõ xuất hiện, chuyển trạng thái, quan hệ nhân quả hoặc kết quả; không dùng hiệu ứng chỉ để lấp thời gian.
- Dùng cùng nhóm easing, thời lượng và cảm giác chuyển động trong toàn deck: reveal mềm, path draw theo chiều cạnh, pop/scale quanh tâm node, nhấn trạng thái bằng màu/độ sáng và kết quả vào có chủ đích. Có thể phối nhiều kỹ thuật khi chúng theo cùng một nhịp kể.
- Thứ tự mặc định khi vào slide: nhãn/tiêu đề → luận điểm → visual chính → nội dung giải thích. Khi chạy thuật toán: bước hiện tại → cạnh/đỉnh bị tác động → trạng thái/bảng → giải thích/kết quả. Bố cục không được giật hoặc đổi vị trí do animation.
- Tránh lặp vô hạn trên nội dung chính; ambient motion chỉ dùng làm nền nhẹ, không cạnh tranh với chữ hoặc mô phỏng. Confetti/particle là điểm kết quả ngắn, không che nội dung và phải được dọn khi rời/reset/chuyển chế độ.
- `prefers-reduced-motion` phải bỏ chuyển động nhưng vẫn hiện đúng đầy đủ trạng thái, kết quả, đường đi và màu/biểu tượng thay thế.

## 5. Điều hướng và điều khiển

- Toàn deck chỉ có **một dock điều khiển cố định** ở đáy màn hình. Điều hướng slide, mục lục, phát/dừng, chạy lại, hiện kết quả và điều khiển bước/tốc độ theo ngữ cảnh phải nằm trong cùng dock.
- Không đặt thêm thanh prev/next hoặc play/reset rời trong thân slide. Slide được đăng ký các điều khiển riêng vào vùng mở rộng của dock chung; luôn phân biệt “chuyển slide” với “bước mô phỏng”.
- Giữ thứ tự, chiều cao, hình dạng, khoảng cách, trạng thái focus/disabled và cách nhấn màu nhất quán. Khi một thao tác không áp dụng, ẩn hoặc disable trong cùng dock thay vì tạo dock khác.
- Dock phải vừa khung ở các viewport kiểm định, không che footer, nội dung hoặc node/cạnh.
- Dock mặc định đóng hoàn toàn; không hiện nút gọi dock, gợi ý phím hoặc trạng thái nổi khi đang đóng. Phím `H` mở/thu dock; bên trong dock có nút ẩn. `←`/`→` luôn điều hướng slide. `↑`/`↓` điều hướng slide thường, nhưng lùi/tiến một bước trong slide có mô phỏng theo bước. `PageUp`/`PageDown`, `Home`/`End` điều hướng slide. `Space` phát/dừng minh họa, không chuyển slide; `R` chạy lại.

### Phần mở đầu trước mô hình hóa

- Năm slide đầu dùng gia phả đời thường: chân dung SVG, tên người nổi bật, nhánh nối vuông góc không có đầu mũi tên. Chưa dùng visual đỉnh–cạnh, ký hiệu đồ thị hoặc thuật ngữ thuật toán. Mã định danh chỉ là thông tin phụ ở hồ sơ người.
- Dùng cùng fixture, mỗi người một thẻ và một chân dung nhất quán; nhánh chung thể hiện cùng phụ huynh, không bổ sung quan hệ hôn nhân. Chân dung minh họa không mang dữ kiện tuổi hoặc năm sinh.
- Mở đầu có timeline tự chạy khoảng tám giây: hiện gia đình theo thế hệ, chuyển khung nhìn nhẹ, về toàn cảnh và hiện câu hỏi; kết thúc đứng yên. Một controller sở hữu toàn bộ timeline. Space tạm dừng/tiếp tục, R và quay lại slide phát từ đầu, Hiện đầy đủ bỏ qua timeline. Reduced motion hiện ngay trạng thái hoàn chỉnh.
- Quy tắc ID, giới tính và chiều mũi tên cho đồ thị kỹ thuật áp dụng từ phần mô hình hóa. Bộ thẻ gia phả đầu bài là một cách thể hiện quan hệ đời thường của cùng dữ liệu.

## 6. Thư viện và triển khai

- Tái sử dụng CSS tokens, component và runtime cục bộ của deck. Các bộ slide có controller riêng vẫn phải dùng chung control shell, status colors, typography và motion helpers.
- Stylesheet riêng theo slide/section chỉ bổ sung cấu trúc hoặc trạng thái đặc thù; không override lại ngôn ngữ màu, tiêu đề, nút hoặc chrome dùng chung.
- Nguồn slide và generator là nguồn chuẩn; không sửa riêng `index.html` nếu nó được build lại từ generator.

## 7. Checklist nghiệm thu visual

- So sánh slide đầu, giữa và cuối cạnh nhau để phát hiện lệch typography, card, màu, footer và dock.
- Render mọi slide ở 1920 × 1080; render các layout/trạng thái đại diện tại 1440 × 900 và 1366 × 768.
- Xem ảnh các trạng thái đầu, giữa, lỗi và kết quả; kiểm tra animation không che nội dung, chồng cạnh/nhãn hoặc làm node nhảy vị trí.
- Kiểm tra một dock duy nhất, phím/chuột điều khiển, rời slide khi animation đang chạy, reset/đổi chế độ và reduced motion.
- Sửa lỗi phát hiện được rồi render lại các slide bị ảnh hưởng. Phân biệt kiểm tra browser/mô phỏng với việc chạy backend Java.


## 8. Quy ước thực thi motion và cỡ chữ

- Vị trí node nằm ở nhóm SVG ngoài; scale/pop/glow nằm ở nhóm visual bên trong. Không scale nhóm đang giữ translate.
- Giữ vị trí node trong trace. Được chuyển bố cục ở bước được ghi rõ như “DAG theo topoOrder” hoặc “Gia phả theo tầng”.
- Một slide chỉ có một owner điều phối motion. Dock dựa vào khả năng controller; không ẩn Play/Replay chỉ vì slide thuộc một section.
- Kiểm định animation phải quan sát cả quá trình, thời điểm đổi số và vị trí node; snapshot cuối đúng chưa chứng minh motion đúng.
- Với phần Topo/Kahn, chữ nội dung chuẩn khoảng 24–28 px trên canvas 1920 × 1080; không dùng media query hạ xuống 12–14 px để ép bố cục vừa khung.

## 9. Kiểm kê animation theo thành phần

- Mỗi node, cạnh và nhóm thẻ nội dung có hiệu ứng khi xuất hiện. Khi chạy trace, chỉ thành phần gắn với hành động cần chuyển động; bảng và khung thông tin tuân theo mục 10. Reduced motion giữ đủ thông tin ở trạng thái tĩnh.
- Ưu tiên pop tại chỗ, nở về kích thước thật theo một nhịp. Vẽ cạnh theo hình học của cạnh. Dùng chuyển vị khi cần minh họa dữ liệu di chuyển, lượt duyệt trên cạnh hoặc bố cục được đổi có chủ đích.
- Giữ hiệu ứng đã hoạt động tốt. Cơ chế bổ sung phải kiểm tra animation hiện có để tránh nhân đôi pop, draw hoặc transform.
- Kiểm tra riêng node, cạnh và thẻ trên mỗi slide. Việc slide có một tiêu đề đang animation chưa chứng minh đồ thị và nội dung đã có animation.
- Kiểm tra cả mở slide, đổi tình huống, bước mô phỏng và Replay; Pause, Reset và rời slide phải dọn hiệu ứng phụ thuộc lượt chạy.

## 10. Thành phần ổn định khi chạy trace

- Bảng trace, panel giải thích và thẻ chứa thông tin có hiệu ứng khi vào slide. Không phát lại reveal/pop của cả khung hoặc hàng sau mỗi bước chỉ vì nội dung thay đổi.
- Trong trace, giữ cấu trúc bảng và vị trí chữ ổn định; cập nhật giá trị và highlight hàng/ô liên quan. Chuyển màu nhẹ được phép, không làm bảng nhảy, phóng to hoặc mờ rồi hiện lại.
- Chuyển động theo bước dành cho hành động thuật toán: thăm node, xét/vẽ cạnh, thêm hoặc lấy phần tử queue/stack, đổi bố cục có chủ đích và kết quả. Không bắt mọi thành phần chuyển động ở mọi bước.

## 11. Màu nhận diện hai nguồn BFS

- Nguồn thứ nhất xanh lam, nguồn thứ hai hồng, suy ra từ query. Dùng chung màu cho node nguồn, cây đường, queue/map, thẻ đường và cạnh evidence; ALL giữ màu của từng nguồn. Node nguồn có nền tint rõ hơn và viền dày, giữ màu khi đang xét/hoàn tất; trạng thái hiện tại bổ sung halo hoặc độ dày.
- Tổ tiên chung nhấn tím; node còn lại ban đầu viền xám. Một cạnh thuộc hai nguồn có hai lớp nét trên cùng hình học, một mũi tên và chú giải.
- Tab chọn fixture, dock điều khiển bước trong tab. Đổi tab hủy tác vụ và reset bước; Reset giữ tab. Phạm vi ba đời được khoanh rõ; đời thứ tư và cạnh ngoài phạm vi dùng nét đứt, không được tô thành evidence của truy vấn ba đời.
