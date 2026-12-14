# Quy tắc triển khai nội dung presentation

Tài liệu này quản lý nội dung, cách giải thích và ý nghĩa dữ liệu. Quy tắc thị giác, điều hướng và animation bắt buộc được định nghĩa trong `design-system.md`; hai tài liệu áp dụng đồng thời. Có thể đổi bố cục hoặc sáng tạo hiệu ứng cho từng slide, nhưng không tạo một ngôn ngữ trình bày riêng tách khỏi deck.

## 1. Người nghe và cách diễn đạt

- Người nghe đã biết kiến thức đồ thị cơ bản. Chỉ nhắc lại kiến thức nền khi cần để hiểu trực tiếp bài toán hoặc lập luận.
- Dùng tiếng Việt học thuật, chính xác, dễ hiểu và thuận miệng khi thuyết trình. Giữ tên thuật toán, class, method, field và enum bằng tiếng Anh khi đó là tên của project.
- Tự tổ chức mạch giải thích phù hợp với nội dung. Có thể dùng Vấn đề → Động cơ → Giải pháp → Minh họa → Kết luận hoặc WHY → WHAT → CONTRACT khi hữu ích; không bắt buộc mọi phần theo một khuôn.
- Mỗi phần cần có mạch lập luận và kết luận rõ. Mỗi slide có một trọng tâm nội dung để người nghe theo dõi được.
- Codex được viết lại, bổ sung giải thích, chọn ví dụ và quyết định số lượng slide theo nhu cầu truyền tải.
- Nội dung cần để hiểu bài phải xuất hiện trực tiếp trên slide. Không phụ thuộc vào ghi chú ẩn, presenter notes hoặc lời nói ngoài slide để hoàn thành lập luận.
- Với deck hiện tại, tích hợp phần giải thích học thuật từ ghi chú vào nội dung hiển thị và bỏ phần ghi chú riêng. Chuyển lời nhắc thuyết trình thành câu giải thích dành cho người nghe; thông tin vận hành, nguồn đối chiếu và kiểm định nằm trong tài liệu bàn giao khi không phục vụ nội dung bài.

### Cân bằng nội dung và visualization

- Mỗi slide cần phối hợp nội dung giải thích với hình minh họa theo mục tiêu học tập. Không để đồ thị, animation hoặc mô phỏng chiếm chỗ khiến thiếu cơ chế, lý do, điều kiện hoặc kết luận cần thiết.
- Không áp dụng tỷ lệ chữ/hình cố định. Slide giải thích ưu tiên không gian cho lập luận; slide trace ưu tiên quan sát trạng thái nhưng vẫn có lời giải thích đủ hiểu bước và ý nghĩa của bước.
- Visualization phải được liên kết rõ với luận điểm: người xem nhận ra hình đang minh họa điều gì, chi tiết nào cần quan sát và rút ra kết luận gì.
- Nếu nội dung quá dày, chia thành các slide có trọng tâm hoặc rút gọn câu chữ mà giữ ý nghĩa. Không giải quyết bằng cách thu nhỏ chữ khó đọc, nhét nội dung vào ghi chú ẩn hoặc chỉ giữ hình mà mất giải thích.
- Có thể giảm kích thước vùng đồ thị để dành không gian cho giải thích, miễn nhãn, chiều cạnh và trạng thái vẫn dễ quan sát.

### Cách viết và tổ chức nội dung trên slide

- Chia nội dung thành các phần có tiêu đề ngắn, thể hiện rõ vai trò như quy tắc, cơ chế, ví dụ, kết quả hoặc giới hạn. Không biến mọi ý thành những khối chữ cùng cấp không có phân nhóm.
- Những ý song song phải trình bày bằng bullet point; mỗi bullet chứa một ý chính, dùng cấu trúc câu nhất quán. Với quy trình có thứ tự, dùng danh sách đánh số hoặc sơ đồ bước.
- Dùng đoạn văn ngắn cho quan hệ nguyên nhân–kết quả hoặc lập luận cần đọc liền mạch; không ép mọi câu thành bullet và không dùng đoạn dài cho danh sách các ý độc lập.
- Viết câu cụ thể, chính xác và tự đủ nghĩa. Khi giải thích thuật toán, làm rõ thao tác, điều kiện thực hiện và lý do hoặc hệ quả cần thiết; tránh chỉ ghi tên khái niệm hay khẩu hiệu.
- Khi trình bày thuật toán, dùng lời giải thích theo từng bước có thứ tự trước khi dựa vào pseudocode hoặc mô phỏng. Mỗi bước phải nói rõ ai/đối tượng nào được xử lý, điều kiện nào được xét, thao tác nào xảy ra và trạng thái nào thay đổi.
- Giải nghĩa ký hiệu, biến, viết tắt và công thức mới ngay trước hoặc tại lần đầu xuất hiện. Không giả định người nghe tự biết nghĩa của ký hiệu như `indeg(v)`, `Q`, `V`, `E` hoặc `O(|V| + |E|)`; giải thích ngắn ngay cạnh chỗ dùng.
- Dùng cách diễn đạt tiếng Việt tự nhiên, thuận miệng khi thuyết trình. Tránh khẩu hiệu chung chung, câu nối lặp theo khuôn và câu nghe trơn tru nhưng không chỉ ra cơ chế cụ thể.
- Có thể dùng số bước, icon và màu để dẫn mắt qua mạch giải thích. Icon chỉ đánh dấu vai trò của bước, không thay cho câu giải thích và phải dùng cùng ngôn ngữ thị giác của deck.
- Phân cấp rõ tiêu đề, câu thông điệp, nội dung và chú thích. Dùng khoảng trắng, căn chỉnh và nhấn mạnh có chọn lọc để người nghe nhận ra mạch đọc.
- Không sao chép nguyên ghi chú dài lên slide. Biên tập lại thành các luận điểm có tổ chức, tránh lặp lại cùng một ý trong tiêu đề, đoạn giải thích và chú thích hình.

## 2. Tính đúng đắn và nguồn kiến thức

- Không tự tạo dữ kiện, kết quả chạy, số liệu hoặc thông tin về implementation chưa được xác nhận. Không thay đổi ý nghĩa thuật toán hoặc hợp đồng dữ liệu.
- Được tạo ví dụ giả lập để giải thích, với điều kiện nêu rõ đó là minh họa và ví dụ tuân thủ các quy ước đang trình bày.
- Phân biệt đặc tả, mã nguồn thực tế, mô phỏng minh họa và kết quả đã thực thi. Không mô tả kiểm tra tĩnh hoặc mô phỏng JavaScript như kết quả chạy Java.
- Ký hiệu, công thức, lời giải thích, pseudocode và visualization phải mô tả cùng một nội dung. Nêu ý nghĩa ký hiệu khi cần và dùng nhất quán.
- Kiểm tra tính đúng đắn của cả các bước trung gian và kết quả cuối. Trạng thái hiển thị phải tương ứng với dữ liệu và ý nghĩa bước đang được giải thích.
- Khi có mâu thuẫn về nội dung chưa được người dùng chốt, nêu rõ điểm mâu thuẫn trước khi kết luận hoặc thay đổi hợp đồng.

## 3. Quy ước mô hình đồ thị gia phả

- Trước phần mô hình hóa, kể bài toán bằng tên người, gia phả quen thuộc và câu quan hệ như “Bình là bố của Minh”. Không giải thích bằng đỉnh, cạnh, đường đi hoặc enum trước khi giới thiệu mô hình. Có thể giới thiệu mã định danh như thuộc tính hồ sơ người.
- Nhánh gia phả đời thường và các bản ghi bằng lời được sinh từ cùng fixture; không thêm người, tuổi, hôn nhân hoặc quan hệ để làm đẹp hình. Bảo có giới tính chưa xác định và dùng chân dung trung tính.

- Mỗi người có một ID định danh nhất quán. ID là nhãn nhận diện chính; tên và giới tính là thuộc tính của người đó.
- Mỗi node đại diện cho một người phải hiển thị ID và giới tính; ID là nhãn chính, giới tính là nhãn phụ. Nếu giới tính không có trong dữ liệu, hiển thị UNKNOWN, không suy đoán.
- Không suy đoán giới tính khi dữ liệu là UNKNOWN.
- Mỗi cạnh (p, c) có hướng từ cha/mẹ p đến con c. Quan hệ hôn nhân không tự tạo cạnh trong mô hình này.
- Dữ liệu hợp lệ là DAG. Phản ví dụ có chu trình phải được ghi rõ là dữ liệu không hợp lệ hoặc một cạnh thử chưa được chấp nhận.
- Không nhân bản một người để ép gia phả thành cây. Trong một trạng thái gia phả, mỗi người có một node và giữ các cạnh thực sự có.
- Các hàng thế hệ thể hiện độ lệch so với target. TOPO_ORDER chỉ đảm bảo cha/mẹ đứng trước con, không quyết định hàng thế hệ.
- Nếu một người có nhiều relationLevels, hiển thị người đó tại level xa target nhất, tức level có trị tuyệt đối lớn nhất. Dương là tổ tiên, âm là hậu duệ, 0 là target. Giữ mọi nhãn quan hệ và cạnh; quy tắc đặt hàng không làm thay đổi kết quả thuật toán.
- Phân biệt chiều cạnh được lưu và hướng truy cập khi tra tổ tiên. Đi ngược để tìm phụ huynh không làm thay đổi nghĩa của cạnh gốc.
- Giữ ID, dữ liệu và quan hệ nhất quán giữa các bước. Có thể đổi hoặc bổ sung bộ dữ liệu minh họa khi cần, nhưng phải nêu rõ sự thay đổi để người nghe không hiểu thành cùng một ví dụ.

## 4. Quy ước hai truy vấn của project

### Hiển thị gia phả

- Truy vấn gồm target, số đời k và hướng ANCESTORS, DESCENDANTS hoặc BOTH.
- Số đời tính cả target; mỗi hướng lấy tối đa k − 1 cạnh. k = 1 chỉ trả target.
- BOTH là hợp của hai hướng. Anh chị em, vợ/chồng hoặc người đồng phụ huynh không tự động thuộc kết quả.
- Thiếu người hoặc thiếu số đời không phải lỗi. Chỉ trả phần tìm được trong dữ liệu; không tạo người hay cạnh để lấp chỗ thiếu.

### Tìm tổ tiên chung trong phạm vi ba đời

- Hai ID truy vấn phải khác nhau. Ba đời của project gồm bản thân, cha/mẹ và ông/bà; từ mỗi người đi ngược tối đa hai cạnh.
- Tập xét gồm chính người nguồn, nên có thể nhận ra quan hệ trực hệ gần. Đường từ một người đến chính họ có 0 cạnh.
- Trả tất cả các đường hợp lệ từ mỗi người đến từng tổ tiên chung trong giới hạn, kể cả đường dài hơn đường ngắn nhất. Không bỏ đường hoặc nhãn để đơn giản hóa kết quả.
- Khi chia đường bằng chứng qua nhiều bước trình bày, vẫn giữ ý nghĩa và tính đầy đủ của kết quả.
- Không phát hiện tổ tiên chung chỉ là kết luận trong phạm vi ba đời và dữ liệu hiện có; không suy thành kết luận tuyệt đối về huyết thống hoặc pháp lý.

## 5. Nội dung về biểu diễn và độ phức tạp

- children[p] chứa các c có cạnh p → c; parents[c] chứa các p có cạnh p → c. Hai chỉ mục được tạo từ cùng một tập cạnh.
- Mỗi đỉnh vẫn có một mục dù danh sách kề rỗng. Mỗi cạnh đóng góp một tham chiếu trong mỗi chỉ mục tương ứng.
- Khi nêu O(|V| + |E|), nói rõ đó là chi phí biểu diễn bảng đỉnh/danh sách kề trong mô hình thuộc tính và tham chiếu có kích thước cố định. Nếu tính chuỗi có độ dài tùy ý, phải tính thêm tổng độ dài chuỗi.
- Không đánh đồng bộ nhớ của chỉ mục với chi phí tạo hoặc lưu tất cả các đường trả về của truy vấn.

Các quy ước ở đây dựa trên ngữ cảnh và quyết định đã chốt trong project presentation/. Tài liệu được cung cấp từ ngoài thư mục này là nguồn ngữ cảnh; không mặc định chúng đã là file nội bộ hoặc dependency của project.


## 6. Giải thích thuật toán và bố cục theo mạch đọc

- Trước thuật toán mới, giải thích định nghĩa, mục đích và dạng kết quả; không để người nghe phải suy ra từ trace.
- Quy trình có thứ tự cần một hướng đọc rõ. Không mặc định chia mọi bước thành các thẻ có kích thước bằng nhau.
- Không kéo giãn thẻ để lấp chiều cao hoặc thu nhỏ chữ để nhét nội dung; điều chỉnh cách chia phần và bố cục.
- Dùng số lần xử lý cụ thể để chứng minh độ phức tạp; câu “hữu hạn lần” chưa đủ chứng minh tuyến tính.
- Thông tin kỹ thuật của renderer/controller như “cùng snapshot” thuộc tài liệu triển khai, không chiếm vùng giải thích trên slide.

## 7. Công thức và ký hiệu toán

- Công thức hiển thị phải viết bằng LaTeX và render bằng KaTeX cục bộ, bao gồm chi phí, bậc vào, điều kiện và công thức mức quan hệ. Không thay công thức bằng chuỗi chữ monospace hoặc ký tự Unicode ghép tay.
- Áp dụng cho cả nội dung nguồn và nội dung sinh khi chạy từng bước. Code, enum, ID và dữ liệu input vẫn giữ nguyên cú pháp của project.
- Kiểm tra render, không chỉ kiểm tra có delimiter: không có lỗi KaTeX, công thức chưa render, tràn ô bảng hoặc chồng nhãn.

## 8. BFS trên đường đi và hình cây trạng thái

- Queue chứa từng RelationshipPath; ancestorPaths gom các đường đã được poll theo ID đỉnh cuối. Không nói mọi đường tới một ID đã đủ tại lần poll đầu.
- Ghi đường vào map trước khi chặn độ dài. Ba đời gồm source và tối đa hai cạnh; không dùng visited theo ID để bỏ route khác trong biên.
- Cây tiền tố có một node cho một đường và phải được ghi rõ là cây trạng thái. Graph người vẫn có một node/người; không đồng nhất hai hình.
- Phân biệt đường đang chờ trong queue với đường đã ghi trong map. Kết quả gom mọi path của từng nguồn theo common ancestor. Slide đối chiếu được trình bày từng cặp đường cùng endpoint theo lựa chọn của người dùng; các cặp chỉ là cách xem, không thêm path ghép hoặc tích cặp vào output.
- Đường đọc từ con lên tổ tiên; evidence giữ cạnh cha/mẹ tới con. Kết quả âm gắn với dữ liệu và cửa sổ ba đời.
- Chứng minh thời gian/bộ nhớ bằng số đường và chi phí index, sort, evidence. Cận bảy đường mỗi nguồn cần giả định tối đa hai phụ huynh; không coi đó là ràng buộc chung của contract có UNKNOWN.
