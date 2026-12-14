# WORKFLOW — Quy trình làm slide toàn project

**Phiên bản: 1.2.** Bổ sung Editorial Writing theo [W01–W10](rules/WRITING_RULES.md) sau Architecture, trước Specs; Controlled Content Editing cho phép biên tập ngôn ngữ trong phạm vi nhưng dừng khi cần đổi quyết định nghiệp vụ hoặc kỹ thuật trọng yếu. Trạng thái/gate của nhiệm vụ hiện tại nằm trong CONTENT_PLAN; tài liệu này không tự cấp quyền tạo nội dung hoặc PPTX.

## Phạm vi, nguồn sự thật và lý do thay đổi

[CONTENT_RULES](rules/CONTENT_RULES.md) quy định yêu cầu nội dung, gồm C09/C10; [Global Narrative Strategy](content/GLOBAL_NARRATIVE_STRATEGY.md) quy định phương pháp truyền đạt. WORKFLOW là nguồn chi tiết duy nhất về trình tự, trách nhiệm, đầu vào/đầu ra, gate và checklist. [AGENTS](AGENTS.md) là chỉ dẫn thực thi bắt buộc cho Codex; [CONTENT_PLAN](content/CONTENT_PLAN.md) là nơi theo dõi trạng thái, không là một workflow thay thế.

Rà soát cho thấy các khoảng trống có thể dẫn tới lỗi kiến trúc:

- Đường đi PLAN → Specs bỏ qua phân bổ kiến thức/visual.
- Gate Global Outline cũ còn xuất hiện cùng workflow mới.
- Storyboard nhiều trạng thái dễ bị dùng trực tiếp làm danh sách slide.
- Kiến thức và lập luận quan trọng có thể bị đẩy sang notes khi diễn giải Slide–Speech Separation.
- QA kỹ thuật chưa tách rõ Content Coverage và Visual Quality.
- Quyền thực hiện build có thể bị nhầm với phê duyệt tất cả tài liệu đầu vào.

Quy trình này đóng các khoảng trống trên. Design System, typography, Node Specification và Editing Rules kỹ thuật đã duyệt tiếp tục có hiệu lực. Những câu giới hạn lượt Phase 2 hoặc tình trạng proof tại thời điểm cũ là provenance, không thay gate hiện hành. Yêu cầu trực tiếp mới nhất của người dùng xác định phạm vi công việc; không tự suy quyền từ một lệnh build lịch sử.

## Trình tự và review gates

**Global Narrative Strategy → Section Content Plan → Visual Storyboard → Content–Visual Architecture → Editorial Writing → Slide Specs → Build → Render → QA**

| Giai đoạn | Trách nhiệm | Đầu vào | Đầu ra | Gate / điều kiện chuyển tiếp |
|---|---|---|---|---|
| 1. Global Narrative Strategy | Người dùng chốt mục tiêu và phương pháp; agent đề xuất/chuẩn hóa nguyên tắc lập luận, giải thích, visual và continuity. | Mục tiêu toàn bài, CONTENT_RULES, các ràng buộc đã duyệt. | Hợp đồng phương pháp; không phải section outline hoặc danh sách slide. | **G1:** người dùng duyệt hoặc ủy quyền phù hợp trước phát triển nội dung; vẫn phải có chỉ định section/phạm vi. |
| 2. Section Content Plan | Agent nghiên cứu phần được giao: mục tiêu, câu hỏi, kiến thức, tiền đề, căn cứ, kết luận và giới hạn; người dùng review nội dung. | Strategy được phép áp dụng, nhiệm vụ section, nguồn/contract/source khi cần. | Kế hoạch nội dung section; chưa khóa slide chi tiết. | **G2:** duyệt mục tiêu, phạm vi và mạch lập luận trước Storyboard. |
| 3. Visual Storyboard | Agent chọn biểu diễn giúp hiểu/kiểm tra kiến thức, xác định dữ liệu, trạng thái và continuity. | Section Content Plan được phép triển khai, Design/Visual Rules. | Visual theo narrative step, các trạng thái cần thấy, điểm neo, phần tái sử dụng và slide–speech dự kiến. | **G3:** duyệt tính đúng và tác dụng truyền đạt trước Architecture. Storyboard không là danh sách slide. |
| 4. Content–Visual Architecture | Agent phân bổ kiến thức và visual thành các nhiệm vụ slide, giải thích việc nhóm/tách. | Plan và Storyboard được phép triển khai, C09/C10. | Manifest slide ID/type, thông điệp, nội dung hiển thị, visual, vai trò narrative; ánh xạ kiến thức ban đầu. | **G4:** duyệt architecture trước tạo Specs; phải xác định kiến thức cốt lõi xuất hiện ở đâu. |
| 5. Editorial Writing | Codex biên tập câu chữ cho tự nhiên, rõ lập luận và phù hợp lời nói; được viết lại, rút gọn phần lặp và sắp xếp lại trong phạm vi đã duyệt. | Architecture được phép triển khai, nội dung/nguồn của section, CONTENT_RULES và [WRITING_RULES](rules/WRITING_RULES.md). | Bản copy theo slide ID và ánh xạ bảo toàn thông điệp, kiến thức, điều kiện, căn cứ, giới hạn, kết luận; ghi rõ điểm còn phụ thuộc phê duyệt. | Không có gate duyệt từng câu cho copy edit. Nếu cần đổi yêu cầu nghiệp vụ, phạm vi, dữ liệu, điều kiện hoặc nhận định kỹ thuật quan trọng, dừng thay đổi đó và xin duyệt. |
| 6. Slide Specs | Agent cụ thể hóa architecture cùng bản copy đã biên tập; không làm mất nội dung cốt lõi để vừa layout. | Architecture được phép triển khai, bản Editorial Writing và nguồn tương ứng phiên bản. | Text hiển thị, layout, đối tượng, trạng thái, notes và nguồn; Content Coverage Check hoàn chỉnh. | **G5:** Specs có phê duyệt hoặc ủy quyền phù hợp **và Content Coverage Check trước build PASS**. Thiếu một điều kiện thì chưa build. |
| 7. Build | Agent thực thi Specs bằng native editable objects, giữ dữ liệu/logic và rules. | Specs hợp lệ, quyền build đúng phạm vi, coverage PASS, contracts/template và công cụ phù hợp. | PPTX và hồ sơ build khớp Specs/phiên bản đầu vào. | Không tự đổi kiến thức, dữ liệu, kết luận hoặc phạm vi. Lỗi kỹ thuật được sửa trong rules; đổi quyết định nội dung phải quay lại gate liên quan. |
| 8. Render | Agent render đúng file PPTX đã xuất. | Bản build xác định được phiên bản/hash. | Đủ ảnh kiểm tra của các physical slides và bằng chứng render. | Thiếu render thì QA hiển thị chưa hoàn tất. Sửa ảnh hưởng hiển thị phải xuất/render lại và kiểm tra phần liên quan. |
| 9. QA | Agent kiểm tra sản phẩm thực tế, công bố kết quả và giới hạn; người dùng review bàn giao. | PPTX, renders, Specs, coverage và rules tương ứng phiên bản. | Content Coverage trên PPTX, Editorial QA, Visual Quality, kiểm tra kỹ thuật và các hạn chế chưa kiểm chứng. | **G6 — Delivery Review:** chỉ coi bản dựng hoàn thành khi tiêu chí bắt buộc đạt; dừng để review, không tự triển khai section tiếp theo. |

G1–G5 mặc định cần người dùng phê duyệt. Người dùng có thể ủy quyền rõ việc triển khai xuyên các gate trong một phạm vi xác định. Build → Render → QA là chuỗi kiểm chứng kỹ thuật sau khi đã đủ quyền và điều kiện vào; không tự thêm gate xin duyệt từng slide nếu không được yêu cầu. Ủy quyền không cho phép bỏ kiểm tra bắt buộc hoặc giấu kiểm tra chưa thực hiện.

Editorial Writing nằm sau Architecture để biên tập đúng nhiệm vụ nhận thức, không viết câu chữ tách rời mục tiêu. Đây là **Controlled Content Editing**: Codex được tự chủ sửa cách diễn đạt, cấu trúc câu, độ dài phần lặp, thứ tự giải thích và tiêu đề trong giới hạn đã duyệt. Từng câu không cần người dùng duyệt riêng. Nội dung sau sửa phải giữ được ánh xạ đến thông điệp, kiến thức, điều kiện, căn cứ, kết luận và giới hạn trong Architecture/nguồn. Nếu biên tập buộc phải đổi một yêu cầu nghiệp vụ, phạm vi, dữ liệu, điều kiện hoặc nhận định kỹ thuật quan trọng, dừng phần phụ thuộc, mô tả khác biệt và xin duyệt trước khi áp dụng.

## Phê duyệt tài liệu và quyền thực hiện

Hai việc phải được ghi riêng:

- **Phê duyệt:** tài liệu, phiên bản/phần nội dung, phạm vi, căn cứ yêu cầu hoặc phản hồi rõ của người dùng.
- **Ủy quyền thực hiện:** các giai đoạn/gate được phép đi qua, section/phạm vi, giới hạn và điểm dừng, căn cứ lời ủy quyền.

Trạng thái tài liệu dùng draft, pending_review, approved, changes_requested hoặc needs_revalidation. Quyền thực hiện không tự đổi draft/pending_review thành approved. Trạng thái kiểm tra PASS/FAIL/NOT_CHECKED cũng tách khỏi trạng thái phê duyệt. Ghi nhận trong hồ sơ theo dõi hiện hành; không bịa chứng cứ phê duyệt.

Quy tắc xử lý:

1. “Hãy build” không tự duyệt Plan, Storyboard, Architecture hoặc Specs còn thiếu/chưa duyệt. Chỉ rõ điều kiện chưa đủ; chỉ thực hiện các bước bổ sung trong phạm vi được giao.
2. Ủy quyền xuyên suốt cho phép qua đúng các gate được bao phủ sau khi hoàn thành đầu vào/đầu ra và kiểm tra bắt buộc. Ghi rõ đây là triển khai theo ủy quyền, không gọi là từng tài liệu đã được người dùng review.
3. Phê duyệt định hướng không tự đồng nghĩa phê duyệt toàn bộ tài liệu, phiên bản mới hoặc thay đổi nội dung.
4. Khi kiến thức, dữ liệu, phạm vi, kết luận hoặc mạch lập luận thay đổi, đánh dấu các đầu ra phụ thuộc cần rà soát lại. Xác nhận lại coverage và gate bị ảnh hưởng; không kế thừa ngầm approval cũ.
5. Sửa geometry/routing/font implementation trong đúng rules và không đổi nội dung được phép xử lý như fix kỹ thuật; vẫn phải render/QA lại phần bị ảnh hưởng.
6. Phê duyệt workflow không phê duyệt một section, một architecture hoặc một bộ Specs. Lượt docs-only không cho phép thao tác slide, kể cả khi lịch sử có quyền build.
7. Biên tập ngôn ngữ theo [WRITING_RULES](rules/WRITING_RULES.md) được phép trong phạm vi đã giao. Nếu chỉ sửa câu chữ mà giữ đầy đủ ý nghĩa cốt lõi, không cần quay lại G2–G4; nếu thay đổi chính kiến thức, căn cứ hoặc kết luận thì quay lại gate tương ứng.

## Trách nhiệm của Architecture và phân biệt đơn vị

Định nghĩa CONTENT, VISUALIZATION, HYBRID và narrative step / visual state / physical slide đặt tại [C09](rules/CONTENT_RULES.md#c09--contentvisual-balance). Architecture phải ánh xạ chúng rõ ràng, không tự đồng nhất.

Manifest tối thiểu phải có:

- Slide ID và loại CONTENT / VISUALIZATION / HYBRID.
- Thông điệp chính và kiến thức bắt buộc hiển thị.
- Với CONTENT/phần lý thuyết HYBRID, ghi kiến thức, cách lập luận và kết luận/cầu nối theo C10 trước layout; chọn phương pháp phù hợp với định nghĩa, cơ chế, so sánh, chứng minh hoặc độ phức tạp. Không biến chúng thành bốn khối cố định.
- Visual hỗ trợ hoặc lý do không cần visual riêng.
- Vai trò trong narrative, lập luận/kết luận và liên hệ với step liên quan.
- Vị trí kiến thức cốt lõi so với phần chỉ diễn giải thêm bằng lời; căn cứ nội dung và quyết định nhóm/tách trạng thái.

Không áp tỷ lệ hay tổng số slide cố định. Không bắt mọi section phải đủ ba loại. Không gán nhãn HYBRID chỉ vì thêm một bullet cạnh graph. CONTENT có thể không có diagram; không chèn hình trang trí để qua heuristic “thiếu visual”. Cảnh báo công cụ phải được đối chiếu với nhiệm vụ slide và ghi rõ cách xử lý, không âm thầm tắt để tuyên bố PASS.

Architecture là contract nội dung riêng. Không thêm field ngoài schema vào design-profile.json hoặc các schema Agent Slides. Việc tạo/sửa architecture phải có phạm vi và quyền triển khai riêng theo các gate; không suy quyền từ quy định workflow.

## Content Coverage Check trước build

Coverage phải được hoàn thành trên Plan → Architecture → Specs cùng phiên bản:

- Mỗi kiến thức bắt buộc có tham chiếu đến slide ID, loại slide và phần nội dung hiển thị cụ thể trong Specs.
- Định nghĩa, điều kiện, cầu nối lập luận và kết luận cốt lõi có điểm neo trên slide; không chỉ nằm trong notes hoặc lời nói.
- Visual phục vụ một điều cần nhận ra; không thay thế phần giải thích hoặc đứng cạnh chữ như trang trí.
- Thuật ngữ/tiền đề được giới thiệu đúng lúc; nhận định nối được với căn cứ và kết luận đúng phạm vi.
- Mỗi physical slide có nhiệm vụ nhận thức; các trạng thái chỉ đổi highlight không bị tách thành slide lặp nhiệm vụ.
- Dữ liệu, ID, nguồn và sự phân biệt lý thuyết/contract/implementation/minh họa nhất quán.
- Specs thực thi đúng phân bổ đã được phép triển khai; thay đổi architecture phải quay lại G4 hoặc quyền ủy quyền tương ứng.

Chỉ ghi PASS khi tất cả kiến thức bắt buộc được bao phủ và không còn thiếu sót bắt buộc. Thiếu/chưa kiểm tra một mục thì ghi FAIL/NOT_CHECKED và chặn build. Phê duyệt hoặc ủy quyền không thay kết quả kiểm tra.

Máy có thể kiểm tra ID, tham chiếu, trường bắt buộc và sự hiện diện text. Sự hiện diện từ khóa không chứng minh kiến thức đã được giải thích đủ; lập luận, tải nhận thức và cân bằng vai trò cần review định tính. Agent tự rà soát theo ủy quyền không được gọi là người dùng đã review.

Biên tập câu chữ phải qua [EDITORIAL_QA_CHECKLIST](rules/EDITORIAL_QA_CHECKLIST.md) ở QA. Checklist đánh giá văn phong, tiêu đề, lập luận, bảo toàn nội dung, mạch và độ vừa chữ; nó bổ sung chứ không thay Content Coverage.

## QA sản phẩm và điều kiện hoàn thành

QA phải phân biệt:

1. **Content Coverage sau build:** đối chiếu kiến thức và nội dung hiển thị thực tế trên PPTX với Specs/coverage. Không tính notes là thay thế kiến thức cốt lõi; không dùng PASS trước build làm bằng chứng sản phẩm đã giữ đủ kiến thức.
2. **Visual Quality:** độ đọc được, mật độ, hierarchy, label/node containment, dữ liệu/chiều cạnh, màu semantic, continuity và template match.
3. **Kiểm tra kỹ thuật/editability:** native objects, quan hệ connector, schema/package, nguồn và phiên bản render. Tách kiểm tra OOXML, render engine và thao tác thực tế trong Microsoft PowerPoint.

Lint/render thành công không chứng minh chất lượng nội dung. Chỉ bàn giao “hoàn thành” khi Content Coverage và Visual Quality cùng các kiểm tra bắt buộc đạt; warning được giữ và giải thích, hạn chế chưa kiểm chứng được công bố. Không tuyên bố đã sửa/lưu/mở lại trong PowerPoint nếu chưa thực hiện.

## Checklist kiểm tra workflow

| Tình huống | Kết quả phải có |
|---|---|
| Lệnh build, Architecture chưa duyệt và không có ủy quyền phù hợp | Dừng trước Specs/build; nêu gate chưa đủ, không tự coi tài liệu đã duyệt. |
| Người dùng ủy quyền rõ từ lập kế hoạch đến QA trong một section | Ghi phạm vi/gate được bao phủ; tạo đủ đầu ra và coverage trước build, không giả trạng thái approved. |
| Có quyền build nhưng coverage thiếu kiến thức cốt lõi | Chặn build; sửa kế hoạch/Specs qua đúng quyền/gate. |
| Hai trạng thái chỉ đổi highlight, không có mục tiêu độc lập hoặc nhu cầu tách theo C07 | Nhóm trong cùng nhiệm vụ slide; không tự sinh hai physical slides. |
| Đầu vào thay đổi sau phê duyệt | Rà soát đầu ra phụ thuộc, cập nhật coverage và gate bị ảnh hưởng. |
| Một slide CONTENT không cần diagram | Đánh giá phần giải thích; không bắt thêm hình hoặc đủ ba loại theo quota. |
| Rút gọn câu để tự nhiên nhưng có nguy cơ bỏ điều kiện hoặc kiến thức | So với coverage và nguồn; giữ lại ý cốt lõi, hoặc dừng nếu cần thay đổi nghiệp vụ/kỹ thuật. |
| Câu chữ lặp, cứng hoặc dịch máy nhưng mục tiêu và kiến thức đã rõ | Codex tự biên tập trong phạm vi đã giao rồi kiểm tra theo WRITING_RULES và Editorial QA Checklist. |
| Copy edit làm phát sinh thay đổi yêu cầu nghiệp vụ hoặc nhận định kỹ thuật quan trọng | Dừng phần thay đổi, báo cáo tác động và xin phê duyệt; không áp dụng ngầm. |
| Pre-build coverage PASS, PPTX thiếu phần giải thích khi export | QA Content Coverage chưa đạt; sửa và kiểm tra lại sản phẩm. |
| Lượt được giao chỉ refactor tài liệu | Không tạo/sửa/render/export slide, không lập architecture/Specs section. |

## Phạm vi lịch sử của lượt refactor docs-only

Đoạn này ghi lại giới hạn của nhiệm vụ refactor trước đây, không là lệnh cấm cho mọi nhiệm vụ tương lai. Yêu cầu trực tiếp mới nhất và trạng thái tại CONTENT_PLAN quyết định quyền hiện hành.


Chỉ cập nhật CONTENT_RULES, GLOBAL_NARRATIVE_STRATEGY, AGENTS, WORKFLOW, CONTENT_PLAN và README ở project trình bày. Không thay nội dung section, PLAN/Storyboard nguồn, Slide Specs, scripts, profile, contracts, template, PPTX hoặc output. Không tạo placeholder. Sau kiểm tra nhất quán tài liệu, dừng tại **Workflow/Ruleset Review Gate**.

## Technical Typography Check

Trước G5/build, classification MATH/CODE/PROSE/DATA_LABEL theo [Technical Typography Rules](rules/TECHNICAL_TYPOGRAPHY_RULES.md) phải đầy đủ đến span/cell; giữ LaTeX source, renderer/version, code provenance và semantic role riêng. MATH xuất SVG vector primary, đo trước bố trí, giữ aspect ratio và inline baseline. Sau export kiểm tra SVG/metadata/relationships, Consolas, prose/node fonts, glyph/overflow và indentation. Không tạo field ngoài schema Agent Slides.

Render before/after bằng cùng một engine và kiểm tra mọi slide trong phạm vi. Báo riêng kiểm tra tự động, render engine và Microsoft PowerPoint thực tế; không tuyên bố đã mở/sửa/lưu trong PowerPoint nếu chưa làm. SVG không sửa trực tiếp bằng Equation Editor. Tham số size và giới hạn renderer ở [TT02/TT05/TT06](rules/TECHNICAL_TYPOGRAPHY_RULES.md). Proof hiện tại giới hạn slide 15 trên bản sao; các slide còn lại phải được xác nhận không đổi. Dừng sau báo cáo pilot.
