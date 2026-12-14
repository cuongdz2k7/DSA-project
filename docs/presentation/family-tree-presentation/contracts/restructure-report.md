# Báo cáo tái cấu trúc project

Ngày: **22/10/2026**. Phạm vi: tổ chức lại dữ liệu Phase 1, cập nhật đường dẫn và xác minh sau di chuyển. **Không thực hiện Phase 2; không tạo slide.**

## 1. Vị trí project

Root hiện tại: `docs/presentation/family-tree-presentation/` tính từ repository.

| Trước | Sau |
|---|---|
| `docs/presentation/templates/Invoice Theme for SME by Slidesgo.pptx` | `templates/template.pptx` bên trong root mới |
| `docs/presentation/output/family-tree/` | `contracts/` bên trong root mới |

Đã chuyển toàn bộ 4.343 file trong thư mục artifacts cũ, bao gồm cache/runtime, raw extraction, screenshots và icon pack; không xóa dữ liệu. File template gốc đổi tên và di chuyển nhưng giữ nguyên SHA-256: `f30578a482eeb84d5de890fe3b64466786c282d81a9bb38c8fa30d7d640e8ad9`.

## 2. Cấu trúc cuối cùng

```text
family-tree-presentation/
├── templates/
│   └── template.pptx
├── contracts/
│   ├── resolved_manifest.json
│   ├── design-profile.json
│   ├── base_template.pptx
│   ├── template_catalog.json, template_layout.json
│   ├── content_layout_catalog.json, content_layout.json
│   ├── archetypes.json, slides_manifest.json, slide_analysis.json
│   ├── design-system.md, visual-analysis.md
│   ├── layout-catalog.md, layout-proposals.md, phase1-report.md
│   ├── slide_screenshots/       [52 PNG]
│   ├── icons/                   [675 XML]
│   ├── contact-sheet-1.png … contact-sheet-5.png
│   ├── extraction-raw/, extraction-upstream/
│   ├── history/pre-restructure/ [bản nguyên vẹn trước sửa đường dẫn]
│   ├── migration-manifest.json, relocation-validation.json
│   ├── preflight.json, package-validation.json và evidence khác
│   ├── run-slides.ps1, validate-relocation.py và helper Phase 1
│   └── .tools/, .uv-cache/, .uv-tools/ [runtime cũ được bảo toàn]
├── rules/
│   ├── DESIGN_RULES.md          [placeholder]
│   ├── CONTENT_RULES.md         [placeholder]
│   ├── VISUAL_RULES.md          [placeholder]
│   └── EDITING_RULES.md         [placeholder]
├── content/
│   ├── CONTENT_PLAN.md          [placeholder]
│   └── SLIDE_SPECS.md           [placeholder]
├── deck/
│   └── README.md               [slides.json: chưa tạo]
├── output/
│   └── README.md               [presentation.pptx, qa-report.json: chưa tạo]
├── README.md
└── AGENTS.md
```

Không tạo file PPTX/QA giả hoặc JSON chưa đúng schema cho phase tương lai. Tên artifact dự kiến được ghi trong README tại `deck/` và `output/`; các tài liệu Markdown tương lai chỉ có trạng thái placeholder.

## 3. Bảo toàn Phase 1 và ranh giới Phase 2

- Giữ tên và nội dung phân tích của `design-system.md`, `layout-catalog.md`, `layout-proposals.md`, `visual-analysis.md` trong `contracts/`; chỉ thêm ghi chú phạm vi và cập nhật đường dẫn.
- Không chuyển đề xuất Phase 1 thành `DESIGN_RULES.md` hoặc `VISUAL_RULES.md` chính thức. Bốn rules files đều chưa có nội dung quy tắc.
- `AGENTS.md` phân biệt rõ: Phase 1 phân tích template/tạo contracts; Phase 2 xây ruleset sau khi được cho phép; các giai đoạn nội dung, dựng deck và QA chưa thực hiện.
- Lưu bản nguyên vẹn trước cập nhật của mọi file text/JSON/helper ở cấp contracts cũ trong [history/pre-restructure](history/pre-restructure/). Screenshots, icons, PPTX và runtime chuyển nguyên bytes; raw extraction không bị viết lại.
- Mọi file ban đầu đều có bản bytes gốc còn tồn tại, tại vị trí mới hoặc trong history. [migration-manifest.json](migration-manifest.json) ghi ánh xạ từng file, hash gốc và nơi lưu bản gốc nếu có thay đổi.

## 4. Cập nhật đường dẫn

- Metadata nguồn trong các contract chính dùng `../templates/template.pptx`, resolve từ `contracts/`.
- Profile vẫn trỏ `base_template.pptx`, `content_layout.json`, `archetypes.json`, `icons` trong cùng thư mục. Không đổi tokens, size, palette hoặc các quyết định thiết kế.
- Screenshot paths giữ tương đối `slide_screenshots/slide_NNN.png`; các liên kết giữa tài liệu phân tích vẫn hoạt động trong contracts.
- Python helpers và renderer dùng đường dẫn template dựa trên vị trí file; cập nhật lệnh và đường dẫn trong báo cáo hiện hành.
- Cache third-party được giữ nguyên. Các executable launcher được tạo từ vị trí cũ có thể chứa absolute path cũ; [run-slides.ps1](run-slides.ps1) gọi module CLI với `PYTHONPATH` tại vị trí mới và đã chạy thành công. Không vá byte trong third-party runtime.
- Đường dẫn cũ trong history/raw extraction/migration script/log là **bằng chứng lịch sử**, không phải tham chiếu vận hành; cố ý không sửa để giữ provenance. Khi dùng dữ liệu, đọc các contract hiện hành ở cấp `contracts/`.

## 5. Kiểm chứng sau di chuyển

Kết quả máy đọc: [relocation-validation.json](relocation-validation.json). CLI: [preflight.json](preflight.json).

- 4.343/4.343 file nguồn được bảo toàn bytes, kể cả những file text đã có bản cập nhật đường dẫn.
- Template gốc và base PPTX giữ hash; source vẫn 52 slide, base vẫn 0 slide.
- Base giữ 2 master, 33 layout; XML thiết kế master/layout/theme tương đương về ngữ nghĩa, không có relationship nội bộ bị thiếu; CRC package không lỗi.
- So sánh 10 artifact JSON chính với snapshot trước di chuyển: dữ liệu ngoài các trường đường dẫn không đổi.
- JSON hiện hành và lịch sử parse được; profile không có field ngoài schema; profile/source/screenshot paths và Markdown links được kiểm tra tồn tại.
- 52 source screenshots đọc được; 675 XML icons còn đủ. Python helper được kiểm tra AST; renderer được kiểm tra cú pháp JavaScript.
- Preflight sau relocation: **`ok: true`**, 0 error; còn 1 warning thiếu `soffice` như Phase 1. Không coi đây là QA của bài trình bày chưa tồn tại.

Chưa kiểm tra bằng Microsoft PowerPoint và chưa render lại toàn bộ nguồn vì di chuyển không thay đổi PPTX/ảnh. Không có yêu cầu hay lý do để chạy lại extraction/training/Java tests trong tác vụ này.

## 6. Trạng thái bàn giao

Project đã sẵn sàng để review cấu trúc. **Ruleset chính thức thuộc Phase 2 và chưa bắt đầu.** `slides.json`, `presentation.pptx`, `qa-report.json` chưa được tạo. Mọi bước tiếp theo chờ yêu cầu người dùng.
