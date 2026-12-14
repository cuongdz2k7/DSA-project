> **Lịch sử:** Yêu cầu người dùng ngày 22/10/2026 đã thay pipeline OMML-first bằng LaTeX → SVG-first. Nội dung dưới đây lưu dấu quyết định trước, không còn là gate hiện hành. Quy tắc đang áp dụng nằm ở [Technical Typography Rules](../../../rules/TECHNICAL_TYPOGRAPHY_RULES.md).

# Historical Native Math Proof Gate — đã được thay thế

Người dùng chốt pipeline OMML native → Microsoft PowerPoint → PNG/PDF bằng phản hồi “ok chốt”. Đây là gate kiểm chứng kỹ thuật trước khi sửa typography toàn deck, không thay kiến trúc nội dung G1–G4, fixture hoặc Design System.

## Trạng thái

**BLOCKED — POWERPOINT_UNAVAILABLE.** Kiểm tra ngày 22/10/2026: không tìm thấy COM ProgID `PowerPoint.Application`, lệnh `POWERPNT.EXE`, App Paths registry hoặc executable ở các đường dẫn Office phổ biến. Chưa chạy PowerPoint để render hoặc sửa/lưu/mở lại. Bằng chứng: [powerpoint-availability.json](../../../output/sections/family-graph-modeling-v3/powerpoint-availability.json).

V2 được giữ nguyên làm bản bàn giao trước; các thử nghiệm V3 chưa đạt và không là release mới. Không tạo thêm preview để giả rằng lỗi đã được nghiệm thu. Bộ proof bên dưới mới là đặc tả kiểm chứng; chưa ghi nhận PASS hoặc đã tạo PPTX proof đạt.

## Bộ proof bắt buộc

| Trường hợp | Nội dung nguồn cần kiểm tra | Điều phải xác minh |
|---|---|---|
| Graph notation | `G=(V,E)`, `(p,c)`, `p\to c`, path qua ID người | Native OMML; đủ biến, dấu ngoặc và mũi tên; đúng chiều/ID, không mất inline math |
| Complexity | `n=\lvert V\rvert,\quad m=\lvert E\rvert`; `\mathcal{O}(n)+\mathcal{O}(m)=\mathcal{O}(n+m)` | Không xuất hiện chữ literal `quad`/`mathcal`; cardinality và Big-O đúng; đủ ký hiệu khi save/reopen |
| Mixed content | Prose Roboto + `children[C]`, `parents[E]` Consolas + equation trong cùng phần giải thích; pseudocode14pt | Font từng vai trò đúng; baseline và spacing rõ; indentation còn nguyên; equation sửa được bằng Equation Editor |

Đây là ba trường hợp kiểm tra, không bắt buộc ba slide hoặc ba layout. Giữ Prata cho title/subheading, Roboto cho prose và Node Specification, Consolas cho code, Cambria Math chỉ trong equation.

## Quy trình nghiệm thu

1. Giữ nguồn LaTeX và expected notation trong manifest; compiler từ chối lệnh không hỗ trợ hoặc biến đổi mất ký hiệu.
2. Kiểm tra PPTX có OMML thật, CODE dùng Consolas và không có raster formula. Static checks chỉ là điều kiện sơ bộ.
3. Mở bằng Microsoft PowerPoint; sửa một biến/toán tử bằng Equation Editor; lưu thành file proof mới và mở lại.
4. Xuất PNG/PDF bằng PowerPoint từ đúng file proof đã lưu; ghi phiên bản ứng dụng và hash PPTX.
5. Xem từng trường hợp: ký hiệu, font, vị trí, baseline, overflow, indentation và tính chỉnh sửa. Chỉ ghi PASS nếu toàn bộ tiêu chí đạt.
6. Sau PASS mới áp dụng phương pháp cho toàn15slide; render/QA lại toàn bộ bằng PowerPoint, rồi bàn giao tại G6.

Không dùng SVG thay equation hoặc hạ chuẩn editability khi chưa có quyết định mới từ người dùng. Không coi fallback/ArtifactTool preview thành bằng chứng PowerPoint đã kiểm chứng.
