# QA Report — Family Graph Modeling, Writing Rules v2

## Kết quả

Đã rà soát toàn bộ 15 slide theo W01–W10 và Editorial QA Checklist. Slide 01 dùng phiên bản thử nghiệm đã chốt; 67 shape văn bản trên slide 02–15 được biên tập. Các ý song song được trình bày bằng bullet khi phù hợp; nội dung vốn đã phân nhóm bằng bảng, cột hoặc sơ đồ được giữ theo cách đó.

## Nội dung và độ phủ

Đối chiếu thủ công với Slide Specs đã duyệt cho thấy K01–K16 vẫn hiện diện. Không đổi dữ liệu, quan hệ, tiêu chí nghiệp vụ, định nghĩa, giới hạn truy vấn, suy luận kỹ thuật hoặc kết luận. Slide 09 vẫn giới hạn kết quả cận huyết theo tiêu chí project: tổ tiên chung trong phạm vi ba đời; không diễn giải thành kết luận pháp lý hay y khoa tổng quát. Bảng chi tiết các chỉnh sửa nằm trong [editorial-copy-manifest.json](editorial-copy-manifest.json).

## Kiểm tra trình bày

- ArtifactTool import và render thành công 15/15 slide ở cùng engine cho bản trước/sau.
- Contact sheet và các slide có thay đổi dài đã được kiểm tra; chữ không bị cắt. Lời dẫn slide 11 được rút gọn để tránh đè lên SVG ký hiệu cạnh. Slide 05 giữ tiêu đề gọn, tránh dồn sát vùng trang trí.
- Hình học, font, cỡ chữ, style các run và ảnh SVG không đổi so với writing-test-v1. Slide 01 giữ bullet PowerPoint native, nhãn đậm và Roboto 12 pt.
- Agent Slides `validate`: PASS. QA: PASS, 0 validate issue và 0 asset issue.
- Lint có 10 warning, cùng loại và ở cùng vị trí như bản nguồn: 7 cảnh báo overlap và 3 visual imbalance. Điểm một cảnh báo visual imbalance ở slide 04 đổi 0.78→0.77; kiểm tra render không thấy overlap nội dung hoặc clipping. Các cảnh báo hình học có từ nguồn nên được giữ nguyên trong phạm vi biên tập câu chữ.
- Preflight: `ok: true`; còn warning tùy chọn vì máy không có `soffice`. `pdftoppm` khả dụng.

## Bảo toàn và giới hạn

Trong 249 phần của package PPTX, chỉ XML slide 02–15 thay đổi so với writing-test-v1; slide 01 được giữ nguyên từ bản đã chốt. Cả 79 media parts đều giống từng byte. Slide count 15, shape count 357, text shape count 239, table count 4, ảnh SVG 36 và unresolved token 0.

Chưa xác minh trực tiếp bằng Microsoft PowerPoint desktop. ArtifactTool tiếp tục cảnh báo tên/face embedded font Roboto và Open Sans như ở bản nguồn; render vẫn hoàn tất.

## Artifact

- PPTX: `presentation-writing-rules-v2.pptx`
- Bản xem trước sau chỉnh: `renders/after-contact-sheet.png`
- So sánh toàn deck: `renders/before-after-contact-sheets.png`
