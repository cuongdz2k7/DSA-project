# Slide 15 LaTeX → SVG pilot

Đây là bản thử nghiệm riêng, dựng từ bản v3 đã dàn lại. Chỉ slide 15 thay đổi; bản v3 nguồn không bị ghi đè.

- [PPTX thử nghiệm](presentation-svg-pilot.pptx)
- [Ảnh before/after](renders/before-after-slide-15.png)
- [Ảnh before](renders/before-slide-15.png) · [Ảnh after](renders/after-slide-15.png)
- [QA report](qa-report.md) · [QA JSON](qa-report.json)
- [LaTeX source, metrics và hashes](math-assets/metadata.json)
- [Các SVG vector](math-assets/)

SVG là đối tượng vector trong PPTX, không chỉnh trực tiếp bằng PowerPoint Equation Editor. ArtifactTool đã render SVG payload; kiểm tra trực tiếp trong Microsoft PowerPoint chưa thực hiện được trong môi trường hiện tại. PNG fallback 4× được nhúng để tương thích.
