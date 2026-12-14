# AGENTS — Family Tree Presentation

## Phạm vi và nguồn quy định

Áp dụng riêng project trình bày trong thư mục này, không thay workflow/source ứng dụng Java. Yêu cầu trực tiếp mới nhất của người dùng xác định phạm vi nhiệm vụ; không suy quyền triển khai từ lịch sử.

- [WORKFLOW.md](WORKFLOW.md) là nguồn chi tiết duy nhất về trách nhiệm, đầu vào/đầu ra, gate và checklist.
- [CONTENT_RULES](rules/CONTENT_RULES.md) C01–C09 là yêu cầu nội dung; [GLOBAL_NARRATIVE_STRATEGY](content/GLOBAL_NARRATIVE_STRATEGY.md) giữ hợp đồng phương pháp truyền đạt.
- [DESIGN_RULES](rules/DESIGN_RULES.md), [VISUAL_RULES](rules/VISUAL_RULES.md), [EDITING_RULES](rules/EDITING_RULES.md) và contracts là nguồn thiết kế/kỹ thuật. Không tự đổi template, palette, typography, Node Specification, dữ liệu hoặc logic.
- [CONTENT_PLAN](content/CONTENT_PLAN.md) theo dõi tiến độ/quyền/phê duyệt, không thay quy trình chuẩn.

## Trách nhiệm theo giai đoạn

Phase 1 chỉ phân tích template và tạo contracts; Phase 2 chuẩn hóa Design System và proof. Các giới hạn nhiệm vụ Phase 2, gate proof và phát biểu “ngoại lệ hiện trống” trong snapshot cũ phải được hiểu theo thời điểm/phạm vi đó. Node hai dòng và ngoại lệ ID14pt/Gender12pt đã được người dùng xác nhận, có record ở VISUAL_RULES và các artifact lịch sử; không bị hủy bởi snapshot proof cũ.

Quy trình nội dung và dựng slide hiện hành:

**Global Narrative Strategy → Section Content Plan → Visual Storyboard → Content–Visual Architecture → Slide Specs → Build → Render → QA**

Codex phải đọc điều kiện vào/ra và gates G1–G6 trong WORKFLOW trước khi thực hiện giai đoạn tương ứng. Không đi thẳng từ Plan/Storyboard đến Specs/build. Các bước lập kế hoạch không tạo PPTX.

## Gate bắt buộc cho Codex

1. Xác định nhiệm vụ hiện tại, tài liệu/phiên bản đầu vào, trạng thái phê duyệt và phạm vi ủy quyền.
2. Mặc định dừng ở gate cần phê duyệt. Chỉ vượt gate có phê duyệt rõ hoặc ủy quyền xuyên suốt bao phủ đúng giai đoạn và phạm vi.
3. Ghi riêng approval tài liệu và execution authorization. Lệnh “build” không tự phê duyệt tài liệu thiếu/chưa duyệt; không coi phê duyệt hướng là phê duyệt toàn bộ tài liệu.
4. Trước Specs phải có Content–Visual Architecture được phép triển khai, xác định phân bổ kiến thức và visual. Không dùng Storyboard làm danh sách slide.
5. **Chỉ được Build khi Specs có phê duyệt hoặc ủy quyền phù hợp và Content Coverage Check trước build PASS**, khớp phiên bản architecture/Specs. Thiếu đầu vào hoặc coverage FAIL/NOT_CHECKED thì chưa build.
6. Ủy quyền không bỏ đầu ra bắt buộc, Content Coverage hoặc QA; không được gọi tài liệu do agent tự review là đã được người dùng duyệt.
7. Thay đổi nội dung/dữ liệu/phạm vi làm đầu ra phụ thuộc cần rà soát lại; trở về gate bị ảnh hưởng. Fix kỹ thuật trong rules được xử lý và render/QA lại, không cần tự thêm gate từng slide.
8. Build được phép phải đi kèm Render → QA. QA phải kiểm tra Content Coverage trên PPTX thực tế, Visual Quality và kỹ thuật; không dùng lint hoặc preflight thay coverage.
9. Sau bàn giao dừng để người dùng review, không tự triển khai section tiếp theo hoặc sửa nội dung đã duyệt ngoài phạm vi.

## C09 và kiến trúc slide

Mỗi slide có vai trò CONTENT, VISUALIZATION hoặc HYBRID, theo định nghĩa tại [C09](rules/CONTENT_RULES.md#c09--contentvisual-balance). Đây không phải template; không áp tỷ lệ, số slide hoặc bắt mọi section đủ ba loại.

Narrative step là bước lập luận; visual state là trạng thái biểu diễn; physical slide là trang PPTX do architecture quyết định. Không tự đồng nhất 1:1 hoặc chuyển mọi reveal/highlight thành slide. Phần định nghĩa, điều kiện, lập luận và kết luận cốt lõi phải hiện diện rõ trên slide; notes chỉ bổ sung diễn giải.

Không thêm hình trang trí để qua lint hoặc gán HYBRID chỉ bằng một bullet cạnh graph. Không thêm các field architecture ngoài schema vào design-profile.json hoặc SlidePlan của công cụ; dùng contract riêng khi nhiệm vụ cho phép tạo architecture.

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

**Workflow/Ruleset Review Gate.** Lượt này chỉ triển khai phương án refactor sáu tài liệu đã được người dùng yêu cầu. Không tạo/sửa/render/export slide, không tạo architecture hoặc Specs cho Family Graph Modeling.

V1 Family Graph Modeling và prototype là sản phẩm lịch sử được giữ nguyên. Người dùng đã phản hồi kiến trúc v1 chưa đạt cân bằng content/visual; việc sản phẩm tồn tại hoặc có QA kỹ thuật không đồng nghĩa nội dung đã được chấp thuận. Quyền build lịch sử không là quyền dựng v2 trong lượt docs-only. Trạng thái chi tiết và lịch sử nằm ở CONTENT_PLAN.
