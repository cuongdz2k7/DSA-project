# Dùng trên Overleaf

1. Chọn **New Project → Upload Project**, rồi tải toàn bộ ZIP này lên.
2. Vào **Menu / Settings → Compiler**, chọn **XeLaTeX**.
3. Chọn `main.tex` làm Main document, rồi bấm **Recompile** (hai lần nếu mục lục chưa cập nhật).

## Chỉnh sửa

- Toàn bộ nội dung bài nằm trong `main.tex`.
- Màu và kiểu chữ được khai báo ở đầu `main.tex`.
- Sáu hình được viết bằng Mermaid trong `diagrams/*.mmd`.
- Bản PDF vector của từng hình nằm trong `figures/` và được LaTeX nạp trực tiếp.
- Font tiếng Việt đã đi kèm trong `fonts/`.

Overleaf không thực thi Mermaid trực tiếp. Khi sửa hình, dựng lại tệp PDF tương ứng bằng Mermaid CLI trên máy và tải tệp PDF mới vào `figures/`.

Ví dụ tại thư mục dự án (cần Node.js):

```sh
npx -p @mermaid-js/mermaid-cli mmdc -i diagrams/01-mo-hinh.mmd -o figures/01-mo-hinh.pdf -c diagrams/mermaid-config.json -b white --pdfFit
```

Lặp lại với hình cần sửa. Các tệp `.svg` là bản vector bổ sung; Overleaf dùng `.pdf`.

## Nội dung

Nguồn: https://docs.google.com/document/d/1-aLi_iu4uqCvITarWVHlzmLl4xyeeZ-vGVsyTYqvvwI/edit

Giữ nguyên nội dung và thứ tự từ nguồn, bao gồm các cách đánh số và tên gọi quan hệ trong ví dụ. Các công thức đã được chuyển sang LaTeX; 7 bảng được dàn lại; 6 hình được dựng lại bằng Mermaid. Những nút giao diện trong ảnh chụp không được đưa vào hình mới.
