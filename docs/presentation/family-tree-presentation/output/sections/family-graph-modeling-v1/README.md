# Family Graph Modeling — bản dựng đầy đủ v1

[PowerPoint](presentation.pptx) · [Preview tổng quan](preview.png) · [24 ảnh render](renders/) · [QA report](qa-report.md) · [Danh sách slide](slide-list.md)

Phạm vi N1–N9, 24 slide vật lý gồm các trạng thái reveal tĩnh. Nội dung: records → nhu cầu nối quan hệ → directed graph → ứng dụng query → DAG/tree → danh sách kề/chỉ mục ngược → bộ nhớ. Không thêm section khác hoặc thuật toán xử lý truy vấn chi tiết.

Text, circle node, attached connector và table là native PowerPoint objects. ID Roboto Bold14pt, Gender Roboto Regular12pt; UNKNOWN hiển thị UNK. Giữ fixture A–F và năm cạnh gốc; chỉ slide13 có E→A được ghi rõ phản ví dụ giả định.

Đã Build → Render → QA → Fix. Mở `presentation.pptx` trong PowerPoint để review editability thực tế; chưa thực hiện bước edit/save/reopen bằng ứng dụng đó trong môi trường hiện tại. Xem đầy đủ warning và giới hạn trong QA report.

`slides.json` là source operations riêng của section; `.build/` giữ authoring scripts, inputs và các revision. `qa/` giữ bằng chứng kiểm tra cuối. `renders/*.layout.json` ứng với PNG cùng tên. Prototype cũ và final presentation toàn bài không bị ghi đè.
