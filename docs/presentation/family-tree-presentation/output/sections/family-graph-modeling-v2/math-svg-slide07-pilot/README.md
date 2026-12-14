# Slide 7 LaTeX → SVG Pilot

This pilot uses `family-graph-modeling-v2/presentation.pptx`, the original deck before the technical typography edits. The original deck was left untouched. The pilot copy changes only slide 7.

## Files

- `presentation-svg-pilot.pptx` — editable PPTX copy with the slide 7 math rendered as SVG.
- `renders/before-slide-07.png` and `renders/after-slide-07.png` — same-engine previews at 2×.
- `renders/before-after-slide-07.png` — side-by-side review image.
- `math-assets/` — six SVG formulas and their LaTeX/font-size/geometry metadata; PNG compatibility fallbacks are in `.build/`.
- `qa-report.md` / `qa-report.json` — validation results and limitations.

## Slide scope

The six math elements are `G=(V,E)` (display math, 20 pt), and inline `V`, `E`, `(p,c)`, `p\to c`, `A\to C\to E` (14 pt). Inline expressions are separate SVG picture objects, aligned to the prose baseline. The surrounding Vietnamese explanations remain native editable text, split into short text objects where an inline equation occurs. Other slide 7 text, the title, and all other slides retain their original content and styling.

The formula SVGs are selectable vector pictures, not PowerPoint Equation Editor objects. The LaTeX source and measured SVG dimensions are retained in `math-assets/metadata.json` for regeneration.
