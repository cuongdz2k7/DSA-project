> **Cập nhật tổ chức 22/10/2026:** Phase 1 chỉ phụ trách phân tích template và contracts. Design System/layout proposals bên dưới là kết quả phân tích chưa phê duyệt; ruleset chính thức thuộc Phase 2. Bản báo cáo trước cập nhật được giữ nguyên byte tại `history/pre-restructure/phase1-report.md`.

# Phase 1 Report — Template Extraction & Design System

Ngày: **21/10/2026**. Trạng thái: **Phase 1 đã hoàn tất phân tích và kiểm chứng khả dụng; dừng chờ người dùng review. Chưa tạo bài thuyết trình.**

## 1. Nguồn và phạm vi

Template thực được cung cấp là `docs/presentation/family-tree-presentation/templates/template.pptx`, không có file `templates/template.pptx` trong đầu vào. Nội dung nhị phân nguồn giữ nguyên; file đã được đổi tên thành `template.pptx` khi tái cấu trúc ngày 22/10/2026 theo yêu cầu người dùng.

SHA-256 nguồn trước/sau: `f30578a482eeb84d5de890fe3b64466786c282d81a9bb38c8fa30d7d640e8ad9`.

Nội dung trong template được đọc như dữ liệu thiết kế/tham khảo; những hướng dẫn sử dụng, ví dụ, marketing, links và credits của template không thay thế yêu cầu người dùng. Không chạy Java, không thay đổi source/contract/test repository và không tạo nội dung trình bày thuật toán.

## 2. Artifact đã tạo

Tất cả nằm trong `docs/presentation/family-tree-presentation/contracts/`.

| Artifact | Kết quả / vai trò |
|---|---|
| `template_catalog.json` / `template_layout.json` | Catalog 31 layout của master nội dung; hai tên là bản sao byte tương đương theo CLI hiện tại và tên trong skill |
| `content_layout_catalog.json` / `content_layout.json` | Compatibility contract; alias phục vụ skill/profile |
| `archetypes.json` | Archetype definitions |
| `resolved_manifest.json` | Contract đã sửa palette đúng master nội dung; 15 archetype có resolved layouts |
| `slides_manifest.json` | 52 slide inventory + đường dẫn screenshot |
| `slide_analysis.json` | Structural analysis theo từng slide |
| `slide_screenshots/` | 52 PNG render từ PPTX gốc |
| `contact-sheet-1.png` … `contact-sheet-5.png` | Review toàn bộ nguồn theo nhóm slide |
| `icons/` | 675 XML icon/group/freeform do CLI trích xuất |
| `base_template.pptx` | Zero-slide base; 2 master, 33 layout, 3 theme được bảo toàn |
| `design-profile.json` | Profile hợp lệ theo schema; base template và content layout dùng đường dẫn tương đối đúng |
| [design-system.md](design-system.md) | Tokens/rules phân biệt extracted, inferred và technical extension |
| [layout-catalog.md](layout-catalog.md) | Tất cả layout và fit/gap với 8 nhu cầu |
| [layout-proposals.md](layout-proposals.md) | 5 composition đề xuất; chưa tạo master/layout mới |
| [visual-analysis.md](visual-analysis.md) | Phân tích XML + render + editability/inheritance |
| `comprehension-gate.json` | Câu trả lời gate sau khi sửa palette |
| `pptx-evidence.json`, `inheritance-evidence.json`, `all-masters-inventory.json`, `theme-xml.json`, `raster-inventory.json` | Bằng chứng đo trực tiếp và nguồn inheritance |
| `package-validation.json`, `phase1-validation.json`, `preflight.json` | Kiểm chứng package, JSON, ảnh, profile và preflight |
| `contract-corrections.json` | Nhật ký sửa contract có nguồn đối chiếu |
| `extraction-raw/`, `extraction-upstream/` | Kết quả extraction gốc, trước normalization; PyPI và upstream cho output tương đương |

Các script `inspect-template.py`, `style-evidence.py`, `normalize-contracts.py`, `complete-validation.py`, `write-catalog.py`, `summarize-evidence.py`, `render-source.mjs` là helper tái lập phân tích/render, không phải code ứng dụng hay slide mới. `.tools`, `.uv-cache`, `.uv-tools` là runtime/dependency cục bộ, không phải phần Design System để commit. Các file `*-schema.json` và `upstream-cli-docs.json` lưu contract CLI/schema đã đọc.

## 3. Preflight và lỗi đã xử lý

### Kết quả cuối

`preflight.json`: **`"ok": true`**, **0 error, 1 warning**.

- Profile load thành công; `template_path`, `content_layout_catalog_path`, `archetypes_catalog_path`, `icon_pack_dir` đều tồn tại.
- Icon pack có 675 XML.
- Contracts chính tồn tại và được đọc.
- Warning: `OPTIONAL_DEPENDENCY_MISSING` vì không có `soffice` (LibreOffice). `pdftoppm` có sẵn.

Không che giấu warning hoặc tạo executable giả để làm preflight sạch. Đã bù ảnh tham chiếu bằng engine artifact-tool, render đủ 52 slide. Vì vậy artifact screenshots sẵn dùng; CLI tự render bằng LibreOffice vẫn chưa khả dụng.

### Toolchain / sửa lỗi

1. Môi trường ban đầu thiếu uv/uvx. Đã cài uv vào `.tools` và dependency vào thư mục output có phạm vi riêng.
2. PyPI `agent-slides 0.1.0a0` thiếu lệnh `preflight`. Đã lấy upstream chính thức `https://github.com/mpuig/agent-slides` tại commit **`820782a5fb8cb8f251d7c0750e4299c321cd068c`**; chạy lại docs/schema, extraction và `slides preflight` từ binary đã cài của commit này. Không sửa source tool để tạo kết quả pass.
3. Schema profile được đọc trước khi tạo profile. Không thêm `font_name`, `secondary_color_hex` hay field ngoài schema.
4. Cả hai extractor chọn theme1 thay vì theme3 cho manifest toàn cục. Đã lưu raw và sửa palette theo relationship master1→theme3; không thay đổi theme trong PPTX. File corrections ghi rõ thay đổi.
5. Screenshot renderer mặc định cần `soffice`; đã dùng artifact-tool import PPTX rồi export từng slide. Lần đầu sandbox gây EPERM với font tạm; đã render lại ngoài sandbox được cấp phép. Log cuối chỉ còn cảnh báo tên/face font embedded.

Lệnh preflight logic đã chạy:

```text
slides preflight --project-dir docs/presentation/family-tree-presentation/contracts --profile docs/presentation/family-tree-presentation/contracts/design-profile.json --compact
```

Để tái lập đúng phiên bản, dùng uvx với `--from git+https://github.com/mpuig/agent-slides@820782a5fb8cb8f251d7c0750e4299c321cd068c`. Binary đã dùng nằm trong `.uv-cache/archive-v0/-bdtvykec08JCkra/Scripts/slides.exe`; đường dẫn cache có thể khác trên máy khác.

## 4. Comprehension gate

1. **Theme accents:** accent1–accent6 đều `#FFFFFF`. Palette nội dung: dk1 `#000000`, lt1 `#FFFFFF`, dk2 `#A1A8C0`, lt2 `#E1E5EE`.
2. **15 archetype có resolved layouts:** `bar_chart`, `big_number`, `content_bullets`, `content_text`, `executive_summary`, `four_column`, `green_panel_text`, `icon_grid`, `line_chart`, `matrix_2x2`, `pie_chart`, `process_flow`, `table`, `three_column`, `two_column`. Mỗi loại có 31 bindings; tên `green_panel_text` là taxonomy của tool, không phải phép thêm màu xanh vào thiết kế.
3. **Split-panel:** extractor không gắn cờ layout nào. Quan sát thủ công: cover0, picture/text16 và section25 có title ở vùng bất đối xứng/bên; ghi là inference.
4. **Zone text_color:** không có color-zone entries trong output; không suy đoán. Dùng palette/inheritance đo trực tiếp: đen trên trắng ở nội dung chính; trắng trên navy ở resource.

## 5. Kết quả validation và giới hạn

- Các JSON chính được parse thành công; profile được CLI validation load theo schema.
- 52 PNG đọc được bằng Pillow; toàn bộ nguồn đã được review qua contact sheets, đối chiếu thêm slide21/37 ở ảnh lớn.
- Source hash không đổi.
- Base PPTX mở bằng parser thành công, CRC không lỗi, 0 slide; 2 master/33 layout/3 theme giữ nguyên cây XML về ngữ nghĩa; không có relationship nội bộ trỏ đến target bị thiếu.
- **Chưa kiểm chứng mở bằng Microsoft PowerPoint:** ứng dụng không có trong môi trường. Không khẳng định đã chạy PowerPoint hoặc đo pixel parity giữa hai engine.
- Chưa kiểm thử glyph tiếng Việt thực tế, animation, tương tác kéo node hay chart data editing trong ứng dụng. Chưa có deck mới để chạy audit overflow/content.
- `resolved_manifest` có các binding heuristic quá rộng và fallback như màu `333333`/vùng content mặc định không thuộc palette đo được. Design System và catalog yêu cầu dùng giá trị đo được; không xem mọi field suy luận tự động là chuẩn thiết kế.

## 6. Những thành phần không chỉnh sửa nội dung bên trong như native object

Ảnh bàn làm việc, ảnh người, map slide19, cầu trang trí/percentage sphere và chart slide23 là raster/picture (kể cả picture placeholders). Có thể thay/crop/resize nhưng không sửa pixel hoặc data series như shape/chart native. Không phát hiện native chart trên nguồn.

Ngược lại title/body là text native; table22/28 và table nguồn2 là native table; hierarchy21, timeline20/26 và matrix29 có các shape/line/text native. Icon/freeform phần lớn có thể đổi màu/ungroup nhưng chưa QA từng icon.

Danh sách part và shape ID có picture nằm trong `raster-inventory.json`; geometry picture layout nằm trong `all-masters-inventory.json`. Base không tự chứa lại các ví dụ diagram/table dưới dạng content slide.

## 7. Mức độ phù hợp với thuật toán

**Phù hợp về identity, phù hợp một phần về layout.** Trục căn, typography Prata/Roboto, màu tiết chế và ví dụ hierarchy tạo cơ sở tốt cho bài gia phả. Giữ identity hiện tại là hướng được khuyến nghị.

Các gap cần composition mới: family graph nhiều đường; graph + queue/stack/visited; trace bước/biến/invariant; input/query/output definitions; comparison theo tiêu chí thuật toán. Xem P1–P5 trong proposals. Body gốc 12 pt là hạn chế khả năng đọc khi chiếu; đề xuất 16 pt cho technical body cần duyệt, chưa tự đổi profile.

Không xác nhận logic/độ phức tạp/kết quả thuật toán trong repository ở Phase 1. Đặc biệt hàng thế hệ, khoảng cách quan hệ và thứ tự topo là những ngữ nghĩa cần đối chiếu nguồn nội dung sau này, không phải quyết định rút ra từ template.

## 8. Quyết định cần người dùng phê duyệt

| Quyết định | Khuyến nghị | Hiện trạng |
|---|---|---|
| Body/label kỹ thuật | Body16 pt, label/trace14–16 pt; giữ title30/subheading20 | Chỉ đặc tả; profile vẫn body12 |
| Semantic states | Palette gốc + viền/nhãn, không thêm màu trạng thái | Chỉ đề xuất |
| Layout bổ sung | Duyệt P1–P5 như native composition trên layout hiện có | Chưa tạo slide/layout/master |
| Primary profile trắng | Giữ nguyên provenance; Phase2 đặt ink/muted-accent minh thị | Profile giữ `FFFFFF`; chưa đổi theme |
| Quy ước gia phả | Một người một node; cạnh có hướng/legend; hàng thế hệ phải có policy được duyệt | Chưa chốt policy thuật toán |
| Điều kiện render cuối | Kiểm tra dấu tiếng Việt và mở PowerPoint ở máy trình chiếu trước khi phát hành | Chưa có ứng dụng để kiểm tra tại đây |

**Dừng tại Phase 1.** Review ba tài liệu Design System/Catalog/Proposals trước khi cho phép Phase 2. Chưa tạo full deck, chưa sửa template nguồn, chưa thêm layout vào master.
