# QA Report — Writing Test, Slide 01 Motivation

## Phạm vi

- Bản nguồn: `math-svg-full-deck-v1/presentation-latex-svg-v1.pptx` (15 slides).
- Bản thử nghiệm: `family-graph-modeling-writing-test-v1.pptx`.
- Chỉ chỉnh slide 01 Motivation. Không triển khai các slide khác.
- Cách trình bày mục tiêu song song dùng hai bullet PowerPoint native, nhãn đậm; nội dung còn lại là text PowerPoint chỉnh sửa được.

## Thay đổi ruleset/workflow

- Tạo `rules/WRITING_RULES.md` với W01–W10 và nguyên tắc Controlled Content Editing.
- Thêm giai đoạn Editorial Writing sau Content–Visual Architecture, trước Slide Specs.
- Tạo `rules/EDITORIAL_QA_CHECKLIST.md`.
- Cập nhật `AGENTS.md`, `WORKFLOW.md`, `README.md`, `rules/CONTENT_RULES.md` để dùng cùng pipeline.
- W03 và checklist yêu cầu dùng bullet points, phân cấp rõ cho các ý song song; không thay C01–C10 hoặc rules thiết kế/typography/editing đã duyệt.

## Editorial review

**PASS.** Mở đầu nêu dữ liệu trực tiếp, sau đó đặt câu hỏi về nhu cầu truy xuất. Hai mục tiêu nghiệp vụ được phân biệt rõ:

1. Dựng nhánh gia phả bằng cách truy xuất các quan hệ cần xem qua nhiều thế hệ.
2. Kiểm tra hôn nhân cận huyết theo tiêu chí của project: có tổ tiên chung trong phạm vi ba đời hay không.

Phần giải thích tiếp nối bằng khó khăn phải nối nhiều bản ghi, rồi kết luận dữ liệu cần được tổ chức để truy xuất chuỗi quan hệ và giải thích căn cứ. Không tuyên bố rằng records không thể truy xuất; không biến kết quả thành kết luận pháp lý hoặc y khoa tổng quát.

## Visual / typography review

**PASS trên render ArtifactTool.** Slide giữ nền, Prata cho tiêu đề, Roboto cho nội dung, màu sắc và hierarchy hiện có. Hai bullet có chấm thật, nhãn đậm, phần giải thích cùng cấp; cả hai nằm trong vùng nội dung, không chạm divider sau khi render. Chữ không bị cắt và kết luận/footer vẫn đọc được. Không đổi font size.

## Kiểm tra tự động

- ArtifactTool import thành công và render đủ 15 slides; ảnh trước/sau đều xuất ở 960×540 bằng cùng engine.
- Kiểm tra package OOXML: 249 phần; chỉ `ppt/slides/slide1.xml` khác bản nguồn. Các slide còn lại, media và thành phần package khác giữ nguyên byte-for-byte.
- Slide 01 có đúng hai đoạn bullet native; nội dung gồm cả hai mục tiêu và tiêu chí “ba đời”.
- Preflight `ok: true`, `issue_count: 1`: cảnh báo tùy chọn `soffice` không khả dụng, nên không thể chạy chuyển PDF bằng LibreOffice trong lượt này. `pdftoppm` có sẵn.

## Giới hạn

Không mở hoặc kiểm tra trực tiếp trong Microsoft PowerPoint. Editability được xác minh từ cấu trúc OOXML và các đối tượng được giữ là shape/text native; hiển thị đã được kiểm tra bằng ArtifactTool. ArtifactTool tiếp tục phát cảnh báo tên/face embedded font Roboto/Open Sans vốn có ở nguồn; đây không phải lỗi mới do chỉnh slide 01.

## Kết luận

Bản thử nghiệm đạt mục tiêu chỉnh sửa slide 01 và kiểm tra bullet formatting. Dùng file này để review trước khi áp dụng writing rules cho các slide khác.
