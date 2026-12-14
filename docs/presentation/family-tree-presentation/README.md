# Family Tree Presentation

**Quyết định hiện tại: LaTeX → SVG-first.** [Rules](rules/TECHNICAL_TYPOGRAPHY_RULES.md) đã áp dụng cho [bản full-deck v1](output/sections/family-graph-modeling-v3/math-svg-full-deck-v1/qa-report.md); slide 15 kế thừa pilot đã duyệt. Microsoft PowerPoint desktop chưa được xác minh trong môi trường này.

[PowerPoint v2](output/sections/family-graph-modeling-v2/presentation.pptx) · [Preview](output/sections/family-graph-modeling-v2/preview.png) · [QA](output/sections/family-graph-modeling-v2/qa-report.md) · [Architecture](content/sections/family-graph-modeling/SLIDE_ARCHITECTURE.md) · [Specs](content/sections/family-graph-modeling/SLIDE_SPECS.md)

**Global Narrative Strategy → Section Content Plan → Visual Storyboard → Content–Visual Architecture → Editorial Writing → Slide Specs → Build → Render → QA**

[WORKFLOW.md](WORKFLOW.md) là nguồn chi tiết duy nhất về giai đoạn, đầu vào/đầu ra, review gates và Content Coverage. [AGENTS.md](AGENTS.md) quy định cách Codex thực thi. [WRITING_RULES](rules/WRITING_RULES.md) quy định Natural Academic Voice và Controlled Content Editing; [EDITORIAL_QA_CHECKLIST](rules/EDITORIAL_QA_CHECKLIST.md) bổ sung bước kiểm tra văn phong. Build chỉ được phép khi Specs đủ quyền và coverage trước build PASS.

[Bản dựng Family Graph Modeling v1 — lịch sử](output/sections/family-graph-modeling-v1/presentation.pptx) · [Preview](output/sections/family-graph-modeling-v1/preview.png) · [QA report](output/sections/family-graph-modeling-v1/qa-report.md) · [Slide list](output/sections/family-graph-modeling-v1/slide-list.md)

[PowerPoint prototype N1–N3](output/prototypes/family-graph-v1/prototype.pptx) · [QA report](output/prototypes/family-graph-v1/qa-report.md) · [Slide list](output/prototypes/family-graph-v1/slide-list.md) · [Review decisions](output/prototypes/family-graph-v1/review-decisions.md)

```text
family-tree-presentation/
├── templates/
│   └── template.pptx
├── contracts/
│   ├── resolved_manifest.json
│   ├── design-profile.json
│   ├── base_template.pptx
│   ├── template_catalog.json / template_layout.json
│   ├── content_layout_catalog.json / content_layout.json
│   ├── archetypes.json, slides_manifest.json, slide_analysis.json
│   ├── design-system.md, visual-analysis.md
│   ├── layout-catalog.md, layout-proposals.md, phase1-report.md
│   ├── slide_screenshots/, icons/, contact-sheet-*.png
│   ├── extraction-raw/, extraction-upstream/, history/
│   ├── migration-manifest.json, relocation-validation.json
│   ├── preflight.json, run-slides.ps1, helpers và evidence khác
│   └── phase2-proof/           [rules coverage, validation,4slide proof và renders]
├── rules/
│   ├── DESIGN_RULES.md       [Phase 2 v1.0]
│   ├── CONTENT_RULES.md      [C01–C08 giữ nguyên; C09/C10]
│   ├── WRITING_RULES.md      [W01–W10, Natural Academic Voice]
│   ├── EDITORIAL_QA_CHECKLIST.md [kiểm tra văn phong và bảo toàn nội dung]
│   ├── VISUAL_RULES.md       [v1.1, node hai dòng]
│   └── EDITING_RULES.md      [Phase 2 v1.0]
├── content/
│   ├── GLOBAL_NARRATIVE_STRATEGY.md [chiến lược đã duyệt]
│   ├── CONTENT_PLAN.md      [trạng thái và workflow Phase 3]
│   ├── SLIDE_SPECS.md       [chỉ mục Specs và trạng thái quyền]
│   ├── sections/family-graph-modeling/ [Plan, Storyboard, Architecture, Specs, Coverage]
│   └── history/            [Global Outline cũ, không còn hiệu lực]
├── deck/
│   └── README.md            [slides.json toàn bài: chưa tạo]
├── output/
│   ├── README.md            [presentation.pptx, QA toàn bài: chưa tạo]
│   ├── prototypes/family-graph-v1/ [PPTX N1–N3 giữ nguyên]
│   ├── sections/family-graph-modeling-v1/ [giữ nguyên lịch sử]
│   └── sections/family-graph-modeling-v2/ [15slide, PPTX, renders, QA, coverage]
├── WORKFLOW.md             [quy trình, Editorial Writing và review gates]
└── AGENTS.md
```

- [Workflow, đầu vào/đầu ra và review gates](WORKFLOW.md)
- [Chỉ dẫn thực thi cho Codex](AGENTS.md)
- [Writing Rules W01–W10](rules/WRITING_RULES.md)
- [Editorial QA Checklist](rules/EDITORIAL_QA_CHECKLIST.md)
- [Báo cáo Phase 1](contracts/phase1-report.md)
- [Báo cáo tái cấu trúc](contracts/restructure-report.md)
- [Phase 2 report và review gate](contracts/phase2-proof/phase2-report.md)
- [PowerPoint proof hiện hành](contracts/phase2-proof/output/design-system-proof-v4.pptx)

Phát hiện/đề xuất Phase 1 và proof Phase 2 giữ nguyên trong contracts như bằng chứng lịch sử. Design System, typography, Node Specification và Editing Rules đã duyệt không đổi. C01–C08 giữ nguyên văn; C09 quy định Content–Visual Balance, ba vai trò slide và phân biệt narrative step/visual state/physical slide. C10 quy định cấu trúc lập luận lý thuyết trước layout, không ép bốn khối. [Global Narrative Strategy](content/GLOBAL_NARRATIVE_STRATEGY.md) giữ năm nhóm phương pháp, làm rõ kiến thức/lập luận cốt lõi phải hiện diện trên slide.

Xem [trạng thái và lịch sử](content/CONTENT_PLAN.md). Global Outline cũ chỉ lưu lịch sử, không là gate hiện hành. Các đường dẫn cũ trong history/raw extraction là provenance. Lượt docs-only đã kết thúc; nhiệm vụ mới cấp quyền dựng v2 riêng. Chưa kiểm chứng sửa/lưu/mở lại trong Microsoft PowerPoint. Không tự triển khai section tiếp theo.
