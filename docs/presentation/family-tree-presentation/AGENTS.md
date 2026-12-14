# AGENTS — Family Tree Presentation

## Phạm vi và nguồn quy định

Áp dụng riêng project trình bày trong thư mục này, không thay workflow/source ứng dụng Java. Yêu cầu trực tiếp mới nhất của người dùng xác định phạm vi nhiệm vụ; không suy quyền triển khai từ lịch sử.

- [WORKFLOW.md](WORKFLOW.md) là nguồn chi tiết duy nhất về trách nhiệm, đầu vào/đầu ra, gate và checklist.
- [CONTENT_RULES](rules/CONTENT_RULES.md) C01–C10 là yêu cầu nội dung; [GLOBAL_NARRATIVE_STRATEGY](content/GLOBAL_NARRATIVE_STRATEGY.md) giữ hợp đồng phương pháp truyền đạt.
- [WRITING_RULES](rules/WRITING_RULES.md) W01–W10 quy định giọng văn; [EDITORIAL_QA_CHECKLIST](rules/EDITORIAL_QA_CHECKLIST.md) là checklist biên tập ở QA. Áp dụng Controlled Content Editing trong phạm vi section đã giao.
- [DESIGN_RULES](rules/DESIGN_RULES.md), [VISUAL_RULES](rules/VISUAL_RULES.md), [EDITING_RULES](rules/EDITING_RULES.md) và contracts là nguồn thiết kế/kỹ thuật. Không tự đổi template, palette, typography, Node Specification, dữ liệu hoặc logic.
- [CONTENT_PLAN](content/CONTENT_PLAN.md) theo dõi tiến độ/quyền/phê duyệt, không thay quy trình chuẩn.

## Trách nhiệm theo giai đoạn

Phase 1 chỉ phân tích template và tạo contracts; Phase 2 chuẩn hóa Design System và proof. Các giới hạn nhiệm vụ Phase 2, gate proof và phát biểu “ngoại lệ hiện trống” trong snapshot cũ phải được hiểu theo thời điểm/phạm vi đó. Node hai dòng và ngoại lệ ID14pt/Gender12pt đã được người dùng xác nhận, có record ở VISUAL_RULES và các artifact lịch sử; không bị hủy bởi snapshot proof cũ.

Quy trình nội dung và dựng slide hiện hành:

**Global Narrative Strategy → Section Content Plan → Visual Storyboard → Content–Visual Architecture → Editorial Writing → Slide Specs → Build → Render → QA**

Codex phải đọc điều kiện vào/ra và gates G1–G6 trong WORKFLOW trước khi thực hiện giai đoạn tương ứng. Không đi thẳng từ Plan/Storyboard đến Specs/build. Các bước lập kế hoạch không tạo PPTX.

## Gate bắt buộc cho Codex

1. Xác định nhiệm vụ hiện tại, tài liệu/phiên bản đầu vào, trạng thái phê duyệt và phạm vi ủy quyền.
2. Mặc định dừng ở gate cần phê duyệt. Chỉ vượt gate có phê duyệt rõ hoặc ủy quyền xuyên suốt bao phủ đúng giai đoạn và phạm vi.
3. Ghi riêng approval tài liệu và execution authorization. Lệnh “build” không tự phê duyệt tài liệu thiếu/chưa duyệt; không coi phê duyệt hướng là phê duyệt toàn bộ tài liệu.
4. Trước Specs phải có Content–Visual Architecture được phép triển khai, xác định phân bổ kiến thức và visual. Không dùng Storyboard làm danh sách slide.
5. Sau Architecture, biên tập nội dung theo W01–W10 trước Specs. Được viết lại, rút gọn câu lặp và sắp xếp nội dung để tăng chất lượng truyền đạt nếu bảo toàn mục tiêu, kiến thức, điều kiện, độ chính xác, dữ liệu, căn cứ và kết luận đã thống nhất. Không loại bỏ kiến thức cốt lõi để vừa layout.
6. Nếu biên tập đòi hỏi đổi yêu cầu nghiệp vụ, phạm vi, dữ liệu, điều kiện hoặc nhận định kỹ thuật quan trọng, dừng thay đổi phụ thuộc đó, báo cáo tác động và xin phê duyệt. Sửa câu chữ trong phạm vi đã duyệt không cần gate xin duyệt từng câu.
7. **Chỉ được Build khi Specs có phê duyệt hoặc ủy quyền phù hợp và Content Coverage Check trước build PASS**, khớp phiên bản architecture/Specs. Thiếu đầu vào hoặc coverage FAIL/NOT_CHECKED thì chưa build.
8. Ủy quyền không bỏ đầu ra bắt buộc, Content Coverage, Editorial QA hoặc QA kỹ thuật; không được gọi tài liệu do agent tự review là đã được người dùng duyệt.
9. Thay đổi kiến thức/dữ liệu/phạm vi làm đầu ra phụ thuộc cần rà soát lại; trở về gate bị ảnh hưởng. Fix kỹ thuật trong rules được xử lý và render/QA lại, không cần tự thêm gate từng slide.
10. Build được phép phải đi kèm Render → QA. QA kiểm tra Content Coverage trên PPTX thực tế, Editorial QA, Visual Quality và kỹ thuật; không dùng lint hoặc preflight thay coverage.
11. Sau bàn giao dừng để người dùng review, không tự triển khai section tiếp theo hoặc sửa nội dung ngoài phạm vi.

## C09/C10 và kiến trúc slide

Mỗi slide có vai trò CONTENT, VISUALIZATION hoặc HYBRID, theo định nghĩa tại [C09](rules/CONTENT_RULES.md#c09--contentvisual-balance). Đây không phải template; không áp tỷ lệ, số slide hoặc bắt mọi section đủ ba loại.

Narrative step là bước lập luận; visual state là trạng thái biểu diễn; physical slide là trang PPTX do architecture quyết định. Không tự đồng nhất 1:1 hoặc chuyển mọi reveal/highlight thành slide. Phần định nghĩa, điều kiện, lập luận và kết luận cốt lõi phải hiện diện rõ trên slide; notes chỉ bổ sung diễn giải.

Không thêm hình trang trí để qua lint hoặc gán HYBRID chỉ bằng một bullet cạnh graph. Không thêm các field architecture ngoài schema vào design-profile.json hoặc SlidePlan của công cụ; dùng contract riêng khi nhiệm vụ cho phép tạo architecture.

C10 áp dụng cho CONTENT và phần lý thuyết của HYBRID: xác định thông điệp, kiến thức, lập luận và kết luận/cầu nối trước layout. Định nghĩa/công thức/ví dụ không thay giải thích hoặc chứng minh tổng quát; chọn phương pháp theo nhiệm vụ. Kiểm tra phần hiển thị trong coverage, không chỉ notes. Đây là cấu trúc logic, không phải bốn ô cố định.

Editorial Writing diễn ra sau Architecture và trước Specs. Tuân thủ [W01–W10](rules/WRITING_RULES.md), không dùng một giọng văn khuôn mẫu cho mọi slide; áp dụng [Editorial QA Checklist](rules/EDITORIAL_QA_CHECKLIST.md) trước khi bàn giao. C01–C10 và Global Narrative Strategy tiếp tục giữ nguyên hiệu lực.

## Thư mục và bảo toàn

- templates/template.pptx là nguồn bất biến; contracts/base_template.pptx và artifacts Phase 1 không sửa để che thay đổi thiết kế.
- contracts/design-system.md và các đề xuất Phase 1 là nguồn phân tích lịch sử; rules chính thức và yêu cầu được duyệt hiện hành quyết định nội dung áp dụng.
- content/GLOBAL_NARRATIVE_STRATEGY.md là phương pháp, không phải mục lục bài; Global Outline cũ chỉ lưu trong content/history/.
- Plan/Storyboard/specs chỉ được tạo/sửa khi nhiệm vụ và gate cho phép. Không tự lập nội dung section khác hoặc placeholder.
- deck/slides.json và output/presentation.pptx dành cho toàn bài; prototype/section có thư mục riêng. Lưu phiên bản riêng khi được giao sửa; không ghi đè artifact cũ nếu chưa được yêu cầu.
- contracts/history/, extraction-raw/, extraction-upstream/ và snapshot nguồn trong output là provenance; giữ nguyên bytes. Đường dẫn cũ ở đó không là đường dẫn vận hành hiện tại.
- Các thư mục .tools, .uv-cache, .uv-tools là runtime lưu từ Phase 1; không sửa third-party để thay workflow.

## Công cụ và giới hạn kiểm chứng

Khi có nhiệm vụ slide phù hợp, đọc skill và schema CLI hiện có trước khi dùng; quy tắc project đã được người dùng duyệt ưu tiên trước default của skill. Khi được phép build/render, chạy preflight theo skill bằng launcher:

```powershell
& ./contracts/run-slides.ps1 preflight --project-dir ./contracts --profile ./contracts/design-profile.json --compact
```

Đường dẫn profile resolve theo contracts/. Không chạy extraction, normalization, preflight build hoặc render chỉ để refactor tài liệu. Phân biệt static OOXML, render engine và kiểm tra thật trong Microsoft PowerPoint; không tuyên bố edit/save/reopen nếu chưa thực hiện.

## Trạng thái hiện tại

**Lịch sử OMML proof — BLOCKED, POWERPOINT_UNAVAILABLE.** Trạng thái này áp dụng cho phương án OMML cũ đã bị thay thế; V2 được giữ làm bản bàn giao trước. Quyết định pipeline mới nhất nằm ở mục Technical Typography Gate bên dưới. Lịch sử G1–G4/G5 của V2: Người dùng đã phê duyệt rõ G1–G4 mới nhất và ủy quyền tạo Specs rồi Build → Render → QA không dừng trung gian. [Approval record](content/sections/family-graph-modeling/APPROVAL.md) ghi nguyên căn cứ. Specs được agent chuẩn hóa theo ủy quyền, không tự gọi là người dùng đã review từng Specs.

C09/C10 đã áp dụng; coverage trước và sau build PASS, artifact và giới hạn kiểm chứng tại [v2](output/sections/family-graph-modeling-v2/README.md). Dừng sau bàn giao để review; không triển khai section khác. Không có quyền sửa Java source hoặc contract ứng dụng.

V1 và prototype giữ nguyên. Gate docs-only của lượt refactor trước là lịch sử; nhiệm vụ build hiện tại được cấp quyền mới rõ ràng, không kế thừa từ lệnh build cũ. Trạng thái/lịch sử chi tiết ở CONTENT_PLAN.

## Technical Typography Gate

Trước mọi build/edit có nội dung kỹ thuật, đọc [TECHNICAL_TYPOGRAPHY_RULES](rules/TECHNICAL_TYPOGRAPHY_RULES.md), phân loại text/table/mixed spans thành MATH/CODE/PROSE/DATA_LABEL trong manifest riêng. MATH giữ LaTeX source và metadata; xuất SVG bằng renderer hiểu LaTeX, đo trước layout, giữ aspect ratio và baseline inline. SVG là vector image, không chỉnh trực tiếp bằng Equation Editor. Không thêm field ngoài schema công cụ. Kiểm tra SVG assets/relationships, Consolas, prose/node fonts, clipping, render và phạm vi slide. PowerPoint visual verification phải được báo riêng; không tuyên bố đã mở/sửa/lưu trong app nếu chưa thực hiện.

### Quyết định hiện hành — LaTeX → SVG-first

Yêu cầu ngày 22/10/2026 thay OMML-first bằng **LaTeX → SVG-first**. Cỡ mặc định: inline 14 pt, display 20 pt, key equation 24 pt, math annotation 12 pt. LaTeX là source of truth; giữ metadata và SVG để tái tạo. OMML-first và [Native Math Proof Gate](content/sections/family-graph-modeling/NATIVE_MATH_PROOF.md) cũ chỉ còn lịch sử. Bản full-deck hiện tại là [math-svg-full-deck-v1](output/sections/family-graph-modeling-v3/math-svg-full-deck-v1/qa-report.md), kế thừa pilot slide 15 và chuyển toàn bộ deck sang SVG; Microsoft PowerPoint desktop chưa được xác minh. Pilot trước đó không còn là phạm vi hiện hành.
