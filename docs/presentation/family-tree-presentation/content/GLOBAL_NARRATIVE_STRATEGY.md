# Global Narrative Strategy — v1.2

**Nền tảng đã được người dùng phê duyệt để lưu và áp dụng**, căn cứ yêu cầu triển khai toàn văn chiến lược và các bổ sung sau đó. Bản v1.2 cập nhật theo phương án Workflow & Ruleset Refactor; bộ tài liệu cập nhật dừng tại Workflow/Ruleset Review Gate. Phê duyệt phương pháp hoặc quyền sửa tài liệu không tự phê duyệt nội dung section.

**Lịch sử v1.1:** bổ sung Slide–Speech Separation, Adaptive Narrative Structure và Logical Transition theo yêu cầu người dùng. **Cập nhật v1.2:** làm rõ kiến thức/lập luận cốt lõi trên slide, áp dụng C09 và phân biệt narrative step, visual state, physical slide. Giữ năm nhóm chiến lược và nguyên văn C01–C08; không mở rộng thành outline, architecture hoặc nội dung section.

Chiến lược chủ đạo là **dẫn dắt bằng câu hỏi, giải thích bằng mô hình và kiểm tra kết luận bằng bằng chứng**.

Mục tiêu là giúp người nghe hiểu: *đang giải quyết điều gì, vì sao cách giải có cơ sở, và kết luận đáng tin đến đâu*. Đây là hợp đồng về phương pháp truyền đạt, chưa xác định cấu trúc bài, nội dung từng phần hoặc số slide.

Đề xuất Global Outline trước đó không còn là phương án đang xin duyệt. CONTENT_RULES C01–C08 giữ nguyên; chiến lược này cụ thể hóa cách áp dụng chúng.

**Quy ước:**

- **Bắt buộc:** điều kiện cần để thông điệp chính xác và lập luận có thể kiểm tra.
- **Khuyến nghị:** phương án mặc định, được điều chỉnh khi có lý do.
- **Ngoại lệ:** cách điều chỉnh có điều kiện; không cho phép vi phạm CONTENT_RULES hoặc Design System đã duyệt.

## 1. Narrative Flow — Dẫn dắt bằng khoảng trống hiểu biết

### Chiến lược

Mỗi **mạch lập luận** phục vụ một câu hỏi hoặc nhu cầu nhận thức có ý nghĩa và dẫn đến câu trả lời có căn cứ. Đường dẫn mặc định được khuyến nghị là:

**Câu hỏi → điều cần hiểu hoặc phân biệt → giải thích và bằng chứng → kết luận có giới hạn.**

Một mạch có thể trải qua nhiều bước trình bày. Chuỗi trên không phải thứ tự bắt buộc hoặc cấu trúc áp cho mọi slide. Các quan hệ giữa câu hỏi, giải thích, bằng chứng và kết luận phải rõ dù thứ tự trình bày thay đổi.

Lựa chọn này giúp người nghe biết tại sao thông tin tiếp theo xuất hiện. Định nghĩa, hình vẽ và chi tiết kỹ thuật đều có nhiệm vụ giải quyết một khoảng trống hiểu biết cụ thể.

| Mức | Nguyên tắc áp dụng | Cách kiểm tra |
|---|---|---|
| Bắt buộc | Mỗi mạch có câu hỏi hoặc nhu cầu nhận thức xác định. Không bắt buộc viết câu hỏi trên màn hình. | Người review diễn đạt được: “Đoạn này giúp trả lời điều gì?” |
| Bắt buộc | Kết luận quay lại trả lời câu hỏi đã đặt, đúng phạm vi bằng chứng. | Đối chiếu câu hỏi đầu và kết luận cuối; phát hiện câu hỏi bị bỏ ngỏ hoặc kết luận vượt phạm vi. |
| Bắt buộc | Thông tin mới có vai trò rõ: định nghĩa, giải thích cơ chế, cung cấp bằng chứng hoặc giới hạn kết luận. | Nếu bỏ thông tin đó mà lập luận không mất gì, cần cân nhắc loại bỏ. |
| Khuyến nghị | Đặt một dự đoán hoặc cách hiểu trực giác trước khi giải thích điểm dễ nhầm. | Dự đoán phải liên quan trực tiếp đến điều sắp làm rõ. |

**Ví dụ:** Khi hai đường đi đến cùng một người có độ dài khác nhau, có thể hỏi: “Chỉ giữ đường ngắn nhất có làm mất thông tin cần trả lời không?” Sau đó dùng dữ liệu và yêu cầu đầu ra để giải thích.

**Ngoại lệ:** Với phần tổng kết hoặc tra cứu, có thể nêu kết luận trước rồi nhắc lại căn cứ. Với khái niệm khó, có thể cho người nghe xem một trường hợp cụ thể trước khi phát biểu câu hỏi chính xác.

### Adaptive Narrative Structure — Chọn đường dẫn theo nhiệm vụ truyền đạt

**Bắt buộc:**

- Chọn thứ tự theo điều người nghe cần hiểu, kiến thức đã có và trở ngại nhận thức; không ép Question → Explanation → Evidence → Conclusion thành công thức.
- Dù đổi thứ tự, mạch vẫn có nhu cầu xác định, căn cứ phù hợp, quan hệ suy luận rõ và kết luận đúng phạm vi. Câu hỏi có thể ngầm định hoặc xuất hiện sau một quan sát mở đầu.
- Đổi thứ tự trình bày không đổi quan hệ phụ thuộc của kiến thức. Thuật ngữ, điều kiện và quy ước phải được giải nghĩa trước lần dùng quyết định đến việc hiểu lập luận. Không trình bày một kết quả chưa được giải thích như điều đã được chứng minh.
- Vẫn bảo đảm C01: nhu cầu hoặc bối cảnh đã được thiết lập trước khi đi sâu kỹ thuật. Khi kết luận xuất hiện trước căn cứ, chỉ rõ đó là nhận định sắp được giải thích hoặc kết quả đã có nguồn; không tạo cảm giác căn cứ đã được trình bày.

**Khuyến nghị:** Chọn một đường dẫn phù hợp, có thể kết hợp nếu phục vụ cùng mục tiêu:

| Tình huống | Đường dẫn có thể dùng | Lý do |
|---|---|---|
| Người nghe chưa thấy nhu cầu | Tình huống → câu hỏi → giải thích → căn cứ → kết luận | Thiết lập lý do trước chi tiết kỹ thuật. |
| Một trực giác phổ biến dễ sai | Dự đoán → phản ví dụ → sửa cách hiểu → giải thích tổng quát | Làm rõ đúng giả định cần thay đổi. |
| Cơ chế khó hình dung | Ví dụ → quan sát thay đổi → rút ra quy tắc → kiểm tra quy tắc | Tạo điểm tựa cụ thể trước hình thức hóa. |
| Cần đánh giá một kết quả | Kết quả → câu hỏi về căn cứ → thiết lập và bằng chứng → giới hạn | Cho người nghe biết đang đánh giá điều gì. |
| Cần tổng hợp điều đã giải thích | Kết luận → nhắc căn cứ chính → ý nghĩa | Giảm lặp lại mà vẫn truy được lập luận. |

Đây là các lựa chọn phương pháp, không phải danh sách phần nội dung hoặc mẫu slide bắt buộc.

**Ngoại lệ:** Có thể rút gọn bước đã được thiết lập trong mạch trước nếu có điểm neo để người nghe truy lại. Không phải nhắc lại mọi định nghĩa, nhưng không được bỏ căn cứ chỉ vì cần nhanh hơn.

**Kiểm tra:** Người review xác định được câu hỏi, căn cứ và kết luận dù chúng không xuất hiện theo thứ tự mặc định; đồng thời chỉ ra được lý do lựa chọn đường dẫn này phù hợp với nhiệm vụ truyền đạt.

## 2. Reasoning Strategy — Nhận định phải có cầu nối từ căn cứ đến kết luận

### Chiến lược

Phát triển nhận định theo ba thành phần:

**Nhận định → căn cứ → lý do căn cứ hỗ trợ nhận định.**

Nguồn dẫn hoặc kết quả quan sát chưa đủ; cần giải thích quan hệ giữa chúng và điều muốn kết luận. Độ sâu chứng minh phụ thuộc tầm quan trọng của nhận định.

| Mức | Nguyên tắc áp dụng | Cách kiểm tra |
|---|---|---|
| Bắt buộc | Nhận định kỹ thuật quan trọng có căn cứ phù hợp: định nghĩa, suy luận, source, test hoặc phép đo. | Với mỗi nhận định, chỉ ra được căn cứ và loại kết luận căn cứ đó cho phép. |
| Bắt buộc | Phân biệt minh họa một trường hợp với chứng minh một tính chất tổng quát. | Không dùng một trace thành công để kết luận thuật toán đúng với mọi đầu vào. |
| Bắt buộc | Nêu giả định hoặc điều kiện nếu thiếu chúng sẽ làm nhận định sai. | Thử bỏ điều kiện: kết luận còn đúng không? Nếu không, điều kiện phải xuất hiện trước hoặc cùng kết luận. |
| Bắt buộc | Khi bằng chứng mâu thuẫn với nhận định dự kiến, phải trình bày sai lệch hoặc thu hẹp kết luận. | Đối chiếu đặc tả, triển khai và bằng chứng; không chọn riêng dữ liệu thuận lợi. |
| Khuyến nghị | Dùng phản ví dụ để kiểm tra những trực giác dễ sai. | Phản ví dụ phải làm lộ đúng giả định đang bị thách thức. |

**Ví dụ:** “Không có hướng quay về điểm xuất phát” phải được giải thích bằng đường đi có hướng; hình có giao cắt hoặc có vòng khi bỏ hướng không đủ để kết luận.

**Ngoại lệ:** Kiến thức nền đã được thống nhất có thể chỉ nhắc lại và dẫn nguồn. Kết luận quan trọng đối với lời giải vẫn cần lập luận tại chỗ; không thể thay hoàn toàn bằng “theo tài liệu”.

## 3. Explanation Strategy — Từ trực giác đến mô hình chính xác

### Chiến lược

Đi từ **điều người nghe đã biết** đến **một phân biệt mới**, rồi mới bổ sung hình thức hóa cần thiết. Sau ví dụ, phải chỉ ra điều gì khái quát được và điều gì chỉ thuộc ví dụ đó.

Không mặc định người nghe biết quy ước riêng của project. Mức kiến thức nền sẽ được xác nhận khi nghiên cứu nội dung được giao.

| Loại nội dung | Cách giải thích khuyến nghị |
|---|---|
| Khái niệm mới | Một trường hợp cụ thể → đặc điểm quyết định → định nghĩa → trường hợp dễ nhầm. |
| Cơ chế xử lý | Trạng thái hiện tại → thao tác → thay đổi → lý do thao tác hợp lệ. |
| Tính đúng | Điều phải được giữ → vì sao mỗi bước giữ được → vì sao kết thúc cho kết quả cần tìm. |
| Chi phí tính toán | Đối tượng được đếm → số lần xử lý → giả định → biểu thức chi phí. |
| Kết quả thực nghiệm | Thiết lập → quan sát → cách diễn giải → giới hạn. |

Đây là các đường giải thích để lựa chọn, không phải các mẫu slide bắt buộc.

**Bắt buộc:**

- Giải nghĩa ký hiệu, thuật ngữ và quy ước trước lần sử dụng quyết định đến việc hiểu lập luận.
- Khi giải thích bước khó, nêu cả **“thay đổi gì”** và **“vì sao”**.
- Giữ rõ sự khác nhau giữa dữ liệu, trạng thái xử lý và cách hiển thị.
- Không đơn giản hóa bằng cách bỏ điều kiện hoặc quan hệ làm thay đổi bài toán.

**Khuyến nghị:** Dùng ví dụ nhỏ nhất vẫn bộc lộ được vấn đề. Chỉ tăng độ phức tạp khi có điều mới cần chứng minh.

**Ngoại lệ:** Với người nghe đã biết khái niệm, có thể bắt đầu từ phát biểu hình thức rồi dùng ví dụ để kiểm tra cách hiểu. Phép tương tự được dùng để mở đầu, nhưng phải chỉ ra chỗ nó không còn đúng nếu có nguy cơ gây hiểu nhầm.

**Kiểm tra:** Sau lời giải thích, người nghe phải có khả năng dự đoán một bước tiếp theo hoặc giải thích một trường hợp tương tự, thay vì chỉ nhắc lại tên kỹ thuật.

## 4. Visual Communication — Mỗi hình có một nhiệm vụ nhận thức

### Chiến lược

Chọn biểu diễn theo điều người nghe cần nhận ra:

| Nhu cầu truyền đạt | Biểu diễn ưu tiên |
|---|---|
| Nhìn thấy cấu trúc hoặc quan hệ | Diagram |
| Hiểu trạng thái thay đổi theo thời gian | Trace |
| Theo dõi giá trị chính xác hoặc đối chiếu thuộc tính | Bảng |
| Hiểu quy tắc xử lý | Lời giải thích, bổ sung pseudocode khi cần |
| So sánh xu hướng hoặc đại lượng | Chart, khi có dữ liệu phù hợp |

Không thêm hình chỉ vì còn khoảng trống.

**Bắt buộc:**

- Hình và lời giải thích dùng cùng ID, dữ liệu, thuật ngữ và quy ước.
- Với trace, người nghe xác định được **bước hiện tại, đối tượng đang xét và thay đổi liên quan**.
- Các biểu diễn cùng một trạng thái phải đồng bộ. Diagram, bảng và lời giải thích không được nói về ba thời điểm khác nhau mà thiếu chỉ báo.
- Màu tuân thủ ngữ nghĩa đã duyệt; kết luận không phụ thuộc riêng vào khả năng phân biệt màu.
- Với graph giữ nguyên dữ liệu giữa các bước, vị trí node ổn định theo VISUAL_RULES hiện hành.

**Khuyến nghị:** Diagram cho thấy *đang tác động ở đâu*; bảng trạng thái cho thấy *giá trị nào thay đổi*; lời giải thích cho thấy *vì sao*. Ba thành phần bổ sung cho nhau, tránh lặp nguyên cùng một nội dung.

**Ngoại lệ:** Nếu cần toàn cảnh để nhận ra quy luật, có thể trình bày trạng thái tổng hợp trước rồi phóng vào chi tiết. Khi đổi cách nhìn, phải chỉ rõ quan hệ với hình trước; không đổi vị trí node trong cùng trace để tạo hiệu ứng.

**Kiểm tra:** Người review phải chỉ được bằng chứng trực quan cho kết luận đang nói. Nếu chỉ thấy trang trí hoặc phải tự suy ra ánh xạ giữa các hình, biểu diễn chưa đạt.

Chiến lược này chưa quyết định chính sách animation. Hiệu quả giải thích phải có thể đánh giá bằng các trạng thái tĩnh được chỉ rõ.

### Slide–Speech Separation — Phân công giữa hình ảnh và lời nói

Slide giữ các điểm neo người nghe cần nhìn, đối chiếu hoặc ghi nhớ, gồm định nghĩa, điều kiện, cầu nối lập luận và kết luận cốt lõi. Lời nói giải thích sâu hơn cơ chế, lý do và cách đọc các điểm neo đã hiện diện. Phân công này giảm đọc lặp nhưng không chuyển toàn bộ kiến thức quan trọng sang notes.

| Hiển thị trực tiếp trên slide khi cần dùng tại bước đó | Ưu tiên giải thích bằng lời nói |
|---|---|
| Thông điệp hoặc câu hỏi cần giữ làm điểm neo; không bắt buộc phải là một câu tiêu đề cố định | Bối cảnh bổ sung, động cơ và câu dẫn vào vấn đề |
| Diagram, ID, chiều cạnh, nhãn, giá trị và trạng thái cần quan sát/so sánh | Cách đọc hình, vì sao xét đối tượng này, vì sao thao tác hợp lệ |
| Định nghĩa, ký hiệu, quy ước, điều kiện, cầu nối lập luận và kết luận cốt lõi cần để hiểu/kiểm tra nhận định | Diễn giải chi tiết thuật ngữ, triển khai sâu các cầu nối đã hiển thị và giải đáp dự kiến |
| Thay đổi quyết định trong trace và bằng chứng cần nhìn để đối chiếu | Diễn giải quá trình theo dõi thay đổi, thay vì đọc lại từng ô |
| Nguồn hoặc nhãn loại bằng chứng đủ để tránh nhầm minh họa với thực thi | Bối cảnh nguồn, phương pháp thu thập và giới hạn phụ trợ chưa cần đọc đồng thời |

**Bắt buộc:**

- Không chuyển hoàn toàn kiến thức, định nghĩa, điều kiện, cầu nối lập luận, kết luận, dữ liệu hoặc bằng chứng cốt lõi sang lời nói/notes. Slide có thể cần thuyết trình để hiểu sâu, nhưng phải hiện diện rõ điều đang khẳng định, lý do cốt lõi và giới hạn cần thiết; không chỉ có visual rồi giấu phần giải thích trong notes.
- Không dùng đoạn văn dài để thay cho lời giải thích chỉ nhằm làm slide tự chứa toàn bộ bài nói. Quyết định hiển thị dựa trên nhiệm vụ nhận thức, không dựa vào mong muốn chép đủ lời thuyết trình.
- Lời nói giải thích các đối tượng và trạng thái đang hiển thị, hoặc báo rõ khi chuyển sang giả định/trường hợp khác. Không âm thầm bổ sung dữ liệu làm thay đổi hình hoặc kết luận.
- Khi review kế hoạch nội dung sau này, chỉ ra phần nào người nghe cần nhìn và phần nào cần nghe đối với các bước khó; chưa tạo kịch bản nói hoặc slide specs ở bước chiến lược này.

**Khuyến nghị:** Lời nói triển khai sâu hơn câu trả lời “vì sao” từ cầu nối lập luận đã hiển thị và hướng sự chú ý đến bằng chứng. Slide giữ cấu trúc, thay đổi, giá trị cần đối chiếu và phần giải thích cốt lõi. Tránh đọc nguyên văn kéo dài; notes chỉ chứa phần diễn giải bổ sung khi đến giai đoạn được phép.

**Ngoại lệ:** Định nghĩa chính xác, phát biểu cần phân tích từng từ, trích dẫn ngắn hoặc công thức đang được giải thích có thể hiển thị đầy đủ và được đọc cùng lúc. Với tài liệu cần đọc độc lập, có thể cần phần giải thích bổ sung riêng sau khi được yêu cầu; không mặc định nhồi toàn bộ bài nói vào slide trình chiếu.

**Kiểm tra:** Thực hiện hai lượt review: (1) chỉ xem slide để phát hiện thiếu điểm neo, điều kiện hoặc bằng chứng trực quan; không yêu cầu slide thay toàn bộ bài nói; (2) xem cùng lời giải thích dự kiến để phát hiện đọc lặp, lời nói lệch trạng thái hoặc thông tin quyết định chỉ tồn tại trong lời nói.

### C09 — Vai trò content/visual và đơn vị trình bày

Áp dụng [C09 và định nghĩa ba vai trò](../rules/CONTENT_RULES.md#c09--contentvisual-balance): CONTENT giải thích kiến thức/lập luận; VISUALIZATION giúp quan sát/kiểm tra ví dụ; HYBRID phục vụ đối chiếu trực tiếp giữa giải thích và visual. Đây là vai trò, không phải template hoặc quota; không bắt mọi section có đủ ba loại.

Narrative step là bước lập luận; visual state là trạng thái biểu diễn; physical slide là trang PowerPoint được quyết định qua architecture. Không tự đồng nhất chúng. Storyboard chỉ xác định phương tiện và trạng thái hỗ trợ; Content–Visual Architecture phải phân bổ kiến thức và visual trước khi tạo Specs. Tách mỗi highlight thành slide mà không có nhiệm vụ nhận thức riêng hoặc lý do theo C07 là không đạt C09.

Kiểm tra: người review chỉ ra được kiến thức bắt buộc hiển thị ở đâu, visual hỗ trợ điều gì và vì sao cần cách nhóm/tách đó. Không xem thêm một bullet cạnh graph là đủ phần giải thích. Quy trình/gates và Content Coverage Check trước build được quy định tại [WORKFLOW](../WORKFLOW.md); chưa tạo artifact section trong tài liệu chiến lược này.

## 5. Information Density & Continuity — Giới hạn số việc người nghe phải làm đồng thời

### Chiến lược

Kiểm soát mật độ bằng **tải suy luận**, ngoài lượng chữ. Một hình ít chữ vẫn khó nếu người nghe phải đồng thời học ký hiệu, dò quan hệ và so sánh nhiều trạng thái.

**Bắt buộc:**

- Mỗi bước trình bày có một thao tác nhận thức chính: hiểu định nghĩa, theo dõi thay đổi, so sánh hoặc đánh giá kết luận.
- Những thông tin cần đối chiếu trực tiếp phải cùng xuất hiện hoặc có điểm neo rõ để nối lại.
- Khi chuyển bước, làm rõ điều nào đã biết, điều nào đang thay đổi và câu hỏi nào còn mở.
- Tách hoặc tổ chức lại khi hai kết luận cần hai chuỗi bằng chứng độc lập, hoặc khi người nghe phải nhớ thông tin đã biến mất để hiểu bước hiện tại.
- Không giảm font hoặc bỏ dữ liệu cần thiết để giữ nguyên bố cục.

**Khuyến nghị:**

- Duy trì ví dụ xuyên suốt khi nó còn phục vụ câu hỏi.
- Dùng tiêu đề hoặc câu chuyển tiếp thể hiện tiến triển hiểu biết.
- Sau một bước suy luận khó, chốt điều vừa xác lập trước khi đưa thêm khái niệm phụ thuộc vào nó.

**Ngoại lệ:** Một hình tổng quan có thể chứa nhiều thành phần nếu nhiệm vụ chỉ là định hướng và có điểm bắt đầu đọc rõ. Bảng tra cứu có thể dày hơn phần giải thích, nhưng không đồng thời buộc người nghe đọc toàn bộ bảng và theo dõi một lập luận mới.

### Logical Transition — Chuyển tiếp bằng quan hệ lập luận

**Bắt buộc:**

- Hai mạch liên tiếp phải nối được bằng một quan hệ xác định: điều kiện cần cho bước sau; kết quả được dùng tiếp; giới hạn dẫn tới câu hỏi mới; đối chiếu hai cách hiểu; hoặc cùng đóng góp cho một mục tiêu chung.
- Khi chuyển mạch, làm rõ điều đã xác lập và lý do điều tiếp theo cần được xem xét. Cầu nối có thể nằm trong lời nói, tiêu đề hoặc điểm neo trực quan; không bắt buộc một slide chuyển tiếp riêng.
- Không dùng số thứ tự, tên chủ đề hoặc “tiếp theo là…” làm cầu nối duy nhất. Nếu hai mạch không suy ra từ nhau, nêu mục tiêu chung và lý do quay sang nhánh còn lại; không bịa quan hệ nhân quả.
- Giả định, ký hiệu, dữ liệu hoặc phạm vi thay đổi phải được báo rõ. Nếu cần một tiền đề chưa được giới thiệu, giải thích hoặc tổ chức lại trước khi tiếp tục.

**Khuyến nghị:** Cầu nối ngắn trả lời được “Ta đã biết gì, còn thiếu gì, vì sao xét điều này bây giờ?”. Ví dụ: “Ta đã xác định được người nằm trong phạm vi; còn phải giải thích họ có quan hệ gì với đối tượng đang xét.” Đây là minh họa cách chuyển, không phải quyết định nội dung hoặc thứ tự bài.

**Ngoại lệ:** Khi quay lại sau một câu hỏi của người nghe hoặc chuyển sang một góc nhìn độc lập, có thể dùng một câu định hướng để nhắc mục tiêu chung và vị trí hiện tại. Không cần tạo quan hệ suy diễn trực tiếp nếu thực tế chỉ có quan hệ bổ sung hoặc đối chiếu.

**Kiểm tra:** Người review viết được một câu nối nêu quan hệ cụ thể giữa hai mạch. Nếu chỉ viết được “sau chủ đề A đến chủ đề B”, phải bổ sung mục đích chuyển tiếp, đổi vị trí hoặc xem lại tính cần thiết của mạch sau. Kiểm tra này diễn ra khi có kế hoạch nội dung cụ thể, không yêu cầu lập outline ở hiện tại.

**Kiểm tra ở gate review nội dung:**

1. Người review xác định được câu hỏi đang giải quyết.
2. Có thể nối nhận định chính với căn cứ và lý do.
3. Thuật ngữ hoặc quy ước cần thiết đã được giới thiệu.
4. Hình, trạng thái và lời giải thích nhất quán.
5. Kết luận không vượt quá bằng chứng.
6. Bước tiếp theo xuất phát từ điều đã xác lập hoặc câu hỏi còn mở.
7. Cách dẫn dắt được chọn theo nội dung, không bị ép vào công thức; các tiền đề cần thiết vẫn được giới thiệu đúng lúc.
8. Slide giữ định nghĩa, điều kiện, cầu nối lập luận, kết luận cốt lõi và bằng chứng cần nhìn; lời nói bổ sung diễn giải, không giấu kiến thức quan trọng trong notes.
9. Chuyển tiếp có quan hệ logic diễn đạt được; thay đổi phạm vi và giả định đã được báo rõ.
10. Architecture phân bổ rõ kiến thức và visual, có vai trò slide và ánh xạ narrative step/visual state/physical slide; không ép tỷ lệ hoặc biến mỗi reveal thành một slide.

Các kiểm tra về lập luận và tải nhận thức cần review của con người; kiểm tra máy chỉ hỗ trợ những phần như tính nhất quán ID, tham chiếu và dữ liệu.

### Đối chiếu các nguyên tắc với CONTENT_RULES

| Quy tắc đã duyệt | Cách bảo đảm tương thích |
|---|---|
| C01 — Nhu cầu trước kỹ thuật | Đường dẫn linh hoạt vẫn thiết lập nhu cầu/bối cảnh trước khi đi sâu kỹ thuật; không buộc phải mở bằng câu hỏi viết trên slide. |
| C02 — Phân biệt loại căn cứ | Không chuyển nhãn loại bằng chứng hoặc điều kiện quyết định hoàn toàn sang lời nói; đổi thứ tự không biến minh họa thành kiểm chứng. |
| C03 — Mục tiêu truyền đạt chính | Thay cách mở đầu không thay mục tiêu; chuyển tiếp phải chỉ ra đóng góp cho mục tiêu. |
| C04 — Cơ chế và lập luận thuật toán | Phần giải thích/lập luận cốt lõi hiện diện trên slide, lời nói triển khai sâu hơn; không ép công thức hoặc bỏ điều kiện. |
| C05 — Ví dụ nhất quán | Hình và lời nói dùng cùng dữ liệu/ID; đổi ví dụ hoặc giả định phải báo rõ. |
| C06 — Visual mang thông tin | Slide giữ phần cần nhìn và đối chiếu; lời nói giải thích vì sao, không thay bằng chứng trực quan bằng lời khẳng định. |
| C07 — Mật độ quyết định cách tách | Phân công slide–speech giảm đọc lặp, không cho phép giảm font, bỏ dữ liệu hoặc cố định số slide; không bắt buộc slide riêng cho mỗi cầu nối. |
| C08 — Liên kết và phạm vi | Logical Transition kiểm tra quan hệ giữa mạch; Adaptive Narrative giữ tiền đề cần thiết, không cho phép nhảy chủ đề hoặc mở rộng ngoài mục tiêu. |
| C09 — Content–Visual Balance | Architecture phân bổ kiến thức/visual trước Specs; kiến thức cốt lõi không chỉ trong notes; không đồng nhất step/state/slide hoặc áp quota. Coverage phải được kiểm tra trước build và đối chiếu lại trên sản phẩm. |

### C10 — Thiết kế lập luận trước layout

Áp dụng [C10](../rules/CONTENT_RULES.md#c10--theoretical-content-structure) cho mọi CONTENT và phần lý thuyết của HYBRID: xác định thông điệp, kiến thức, lập luận và kết luận/cầu nối trước layout. Chọn cách giải thích theo định nghĩa, cơ chế, so sánh, chứng minh hoặc độ phức tạp; không ép thành bốn ô. Định nghĩa/công thức/ví dụ không thay phần giải thích hoặc chứng minh tổng quát. Kiến thức cốt lõi phải hiện diện trên slide; notes bổ sung.

| Quy tắc | Cách bảo đảm |
|---|---|
| C10 — Theoretical Content Structure | Architecture và Specs ghi cấu trúc lập luận; coverage kiểm tra phần hiển thị, không chỉ từ khóa hoặc notes; giữ nguyên năm nhóm chiến lược. |

## Áp dụng và cổng tiếp theo

**Global Narrative Strategy → Section Content Plan → Visual Storyboard → Content–Visual Architecture → Slide Specs → Build → Render → QA**

[WORKFLOW.md](../WORKFLOW.md) là nguồn chi tiết duy nhất về đầu vào/đầu ra, trách nhiệm, review gates, quyền xuyên suốt và Content Coverage Check. Mặc định dừng tại gate cần phê duyệt; lệnh build không tự phê duyệt tài liệu đầu vào. Trước Specs phải có architecture được phép triển khai; trước build phải có Specs đủ quyền và coverage PASS. QA sau build phải kiểm tra nội dung hiển thị thực tế, không dùng PASS kế hoạch hoặc lint thay chất lượng nội dung.

Tài liệu chiến lược không quyết định section outline, danh sách thuật toán, số slide, architecture hoặc Specs. Trạng thái vận hành hiện tại được theo dõi tại [CONTENT_PLAN](CONTENT_PLAN.md) và chỉ dẫn thực thi tại [AGENTS](../AGENTS.md), tránh giữ một gate section lỗi thời trong hợp đồng phương pháp.

Tham chiếu: [CONTENT_RULES](../rules/CONTENT_RULES.md), [DESIGN_RULES](../rules/DESIGN_RULES.md), [VISUAL_RULES](../rules/VISUAL_RULES.md), [EDITING_RULES](../rules/EDITING_RULES.md).
