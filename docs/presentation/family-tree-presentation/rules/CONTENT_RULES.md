# CONTENT_RULES — v1.2

C01–C08 đã được người dùng phê duyệt trong Phase 3 và giữ nguyên văn. C09 được bổ sung theo yêu cầu refactor workflow; C10 được người dùng yêu cầu ghi file và áp dụng trong lệnh dựng Family Graph Modeling theo G1–G4 mới nhất đã duyệt. Quyền/phê duyệt của từng section được ghi riêng tại [CONTENT_PLAN](../content/CONTENT_PLAN.md); không suy quyền build từ việc ruleset tồn tại.

[WRITING_RULES](WRITING_RULES.md) W01–W10 quy định cách biên tập câu chữ và không thay đổi C01–C10. Dùng cùng [Editorial QA Checklist](EDITORIAL_QA_CHECKLIST.md) để kiểm tra văn phong và bảo toàn kiến thức.

| ID | Quy tắc | Cách áp dụng |
|---|---|---|
| C01 | Giải thích nhu cầu trước khi đưa ra kỹ thuật. | Một khái niệm hoặc thuật toán phải gắn với câu hỏi nó giải quyết. Ví dụ: giải thích nhu cầu tìm quan hệ giữa hai người trước khi giới thiệu cách duyệt graph. |
| C02 | Phân biệt lý thuyết, contract, triển khai và kết quả kiểm chứng. | Phát biểu về project phải có nguồn tương ứng. Ví dụ minh họa không được trình bày như kết quả chạy chương trình; hành vi mong muốn không được coi là hành vi đã kiểm thử. |
| C03 | Mỗi section có một mục tiêu truyền đạt chính. | Kế hoạch section phải nêu: người nghe cần hiểu gì sau phần này, các câu hỏi cần trả lời, bằng chứng cần trình bày và phạm vi loại trừ. |
| C04 | Trình bày thuật toán bằng cơ chế và lập luận. | Với thuật toán được chọn, giải thích bài toán con, input/output, ý tưởng, diễn tiến trên ví dụ và chi phí tính toán. Điều kiện đúng hoặc giới hạn phải được nêu khi ảnh hưởng đến kết luận. Không bắt buộc mỗi mục thành một slide. |
| C05 | Dùng ví dụ xuyên suốt khi phù hợp. | Giữ ID, dữ liệu và quan hệ nhất quán giữa các hình và trace. Mỗi ví dụ phải chứng minh một điểm cụ thể; chỉ thêm trường hợp mới khi ví dụ hiện tại không thể hiện được điểm đó. |
| C06 | Visual phải mang thông tin cần giải thích. | Sơ đồ dùng để thấy quan hệ; trace dùng để thấy trạng thái thay đổi; bảng dùng để đối chiếu. Màu semantic tuân thủ Design System và đi kèm nhãn hoặc chú giải khi cần. |
| C07 | Số slide được quyết định sau khi phân tích nội dung. | Tách slide khi xuất hiện hai mục tiêu giải thích độc lập, ví dụ cần diễn tiến riêng hoặc nội dung vượt khả năng đọc ở cỡ chữ đã duyệt. Không giảm font để giữ số slide. |
| C08 | Duy trì mạch lập luận và giới hạn phạm vi. | Mỗi section phải sử dụng kiến thức đã được giới thiệu hoặc giải thích thuật ngữ mới tại chỗ. Nội dung không giúp đạt mục tiêu section sẽ được bỏ hoặc ghi nhận để xem xét sau. |

## C09 — Content–Visual Balance

> Mỗi mạch lập luận phải được triển khai bằng nội dung giải thích và phương tiện trực quan phù hợp. Các định nghĩa, điều kiện, lập luận và kết luận cốt lõi phải hiện diện rõ ràng trên slide. Visual không được thay thế phần giải thích; content cũng không được chỉ là những đoạn văn được đặt cạnh hình trang trí. Mỗi slide phải được phân loại CONTENT, VISUALIZATION hoặc HYBRID và có nhiệm vụ truyền đạt cụ thể. Không biến từng trạng thái reveal thành một slide độc lập nếu trạng thái đó không có mục tiêu nhận thức riêng.

### Ba vai trò slide

| Vai trò | Nhiệm vụ chính | Cách kiểm tra |
|---|---|---|
| CONTENT | Giải thích khái niệm, định nghĩa, cơ chế, điều kiện, lập luận hoặc kết luận. Có thể dùng công thức và bảng khái niệm; không bắt buộc có diagram. | Người review chỉ ra được kiến thức và cầu nối lập luận đang hiển thị, không phải chỉ tên chủ đề hoặc nhãn bên cạnh graph. |
| VISUALIZATION | Giúp quan sát hoặc kiểm tra ví dụ, cấu trúc, trạng thái hay quá trình; có nhãn và chú thích cần thiết. | Hình trả lời một câu hỏi quan sát cụ thể và nối được với phần giải thích liên quan. |
| HYBRID | Giữ phần giải thích và bằng chứng trực quan cùng xuất hiện để đối chiếu trực tiếp. | Người review nối được một phát biểu đang hiển thị với bằng chứng trong visual cùng trạng thái. |

Đây là vai trò truyền đạt, không phải template cố định. Phân loại theo nhiệm vụ nhận thức chính, không theo số hình hoặc số chữ. Không áp tỷ lệ, số lượng hoặc bắt buộc mọi section có đủ ba loại; sự phân bổ phải được giải thích bằng nhu cầu của nội dung. Một nhãn hoặc một bullet thêm cạnh graph không tự biến slide thành HYBRID.

### Ba đơn vị lập kế hoạch

- **Narrative step:** một bước trong lập luận làm thay đổi hiểu biết.
- **Visual state:** một trạng thái của biểu diễn, dữ liệu hoặc highlight.
- **Physical slide:** một trang PowerPoint được quyết định qua Content–Visual Architecture.

Không tự động đồng nhất ba đơn vị hoặc dùng quan hệ 1:1. Một narrative step có thể dùng nhiều slide; nhiều visual states có thể cùng phục vụ một slide. Tạo slide riêng phải có mục tiêu nhận thức độc lập, hoặc nhu cầu tách do tải nhận thức/khả năng đọc theo C07; đổi highlight đơn thuần không đủ lý do.

### Phần bắt buộc hiển thị

Định nghĩa, điều kiện, cầu nối lập luận và kết luận cốt lõi phải có điểm neo rõ trên slide. Lời nói/notes diễn giải sâu hơn, không là nơi duy nhất chứa kiến thức quyết định đến việc hiểu hoặc kiểm tra kết luận. Không thay thiếu nội dung bằng cách chèn đoạn văn dài cạnh hình trang trí. Phân công slide–speech phải được xác định trong architecture và Specs.

## C10 — Theoretical Content Structure

> Với slide thiên về lý thuyết, Codex phải thiết kế thứ tự tiếp nhận kiến thức trước khi thiết kế layout. Mỗi slide cần xác định thông điệp chính, kiến thức cốt lõi, lập luận giải thích và kết luận hoặc cầu nối cần thiết. Các thành phần này được tổ chức linh hoạt theo nhiệm vụ nhận thức, không ép thành bốn khối cố định. Định nghĩa không được thay thế cho giải thích; công thức không được thay thế cho lập luận; một ví dụ không được coi là chứng minh tổng quát.

Quy tắc chung cho mọi section, được người dùng yêu cầu áp dụng trong lệnh dựng Family Graph Modeling theo G1–G4 mới nhất. Áp dụng cho CONTENT và phần lý thuyết của HYBRID. C09 phân bổ content/visual; C10 kiểm tra cấu trúc lập luận bên trong phần lý thuyết.

| Nhiệm vụ | Cách truyền đạt và kiểm tra |
|---|---|
| Định nghĩa | Xác định đối tượng, phát biểu chính xác, giải nghĩa thành phần và phạm vi; ký hiệu không thay phần giải thích. |
| Cơ chế | Nêu dữ liệu đang có, quy tắc, điều thay đổi và vì sao quy tắc đáp ứng mục tiêu. |
| So sánh | Dùng cùng tiêu chí, giải thích khác biệt và hệ quả; không chỉ liệt kê hai cột. |
| Chứng minh | Giữ tiền đề, bước suy luận và kết luận tổng quát; ví dụ chỉ minh họa. |
| Độ phức tạp | Xác định đối tượng được đếm, quy tắc đóng góp, phép tổng hợp và giả định. |

Xác định thông điệp, kiến thức, lập luận và kết luận/cầu nối trong architecture/Specs trước layout; đây không phải layout bốn ô. Phần cốt lõi phải hiện diện trên slide, notes chỉ bổ sung. Tách khi có bước hiểu trung gian cần thiết hoặc không vừa ở font đã duyệt; không tạo trang chỉ vì đổi highlight.

## Workflow hiện hành và cổng duyệt

**Global Narrative Strategy → Section Content Plan → Visual Storyboard → Content–Visual Architecture → Slide Specs → Build → Render → QA**

[WORKFLOW.md](../WORKFLOW.md) là nguồn chi tiết duy nhất về trách nhiệm, đầu vào/đầu ra, gate, quyền triển khai và checklist. [AGENTS.md](../AGENTS.md) quy định cách Codex thực thi; [CONTENT_PLAN.md](../content/CONTENT_PLAN.md) theo dõi trạng thái.

- Mặc định dừng để review tại các gate cần phê duyệt; chỉ qua gate khi có phê duyệt rõ hoặc ủy quyền xuyên suốt đúng phạm vi.
- Architecture phải xác định phân bổ kiến thức/visual trước khi tạo Specs. Storyboard không là danh sách slide.
- **Content Coverage Check trước build phải PASS** trên architecture và Specs tương ứng phiên bản. Quyền triển khai không thay kết quả coverage.
- QA sau build phải kiểm tra lại coverage trên nội dung thực tế trong PPTX, đồng thời kiểm tra Visual Quality và kỹ thuật. PASS của kế hoạch hoặc lint không chứng minh sản phẩm đủ kiến thức.
- Lệnh yêu cầu build không tự phê duyệt các tài liệu chưa duyệt. Không tự sửa section đã duyệt hoặc chuyển sang section khác.
- Các bước lập kế hoạch không tạo PowerPoint; Build là giai đoạn riêng có điều kiện vào.

Global Outline cũ chỉ là lịch sử, không còn là gate vận hành. Nội dung C01–C08 được giữ nguyên; đoạn workflow cũ được thay bằng quy trình người dùng yêu cầu.
