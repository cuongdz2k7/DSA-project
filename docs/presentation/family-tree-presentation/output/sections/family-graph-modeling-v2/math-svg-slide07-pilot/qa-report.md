# QA Report — Slide 7 LaTeX → SVG Pilot

## Result

**PASS in the available automated/render environment.** The pilot was built from the original v2 deck and only slide 7's slide XML changed. Package relationships and content types were updated to attach the six formula SVGs and six PNG compatibility fallbacks. Existing content on slides 1–6 and 8–15 is byte-for-byte unchanged.

## Before/after render

Both previews were imported and rendered with ArtifactTool at 2× (1920×1080 px). The comparison is in `renders/before-after-slide-07.png`.

## Checks

| Check | Result |
|---|---|
| PPTX package integrity | PASS — 15 slides, zero structural findings |
| Layout geometry | PASS — zero findings and zero warnings |
| Agent Slides validation | PASS — zero issues |
| Agent Slides asset checks | PASS — zero issues |
| Agent Slides lint | PASS with 10 warnings on both source and pilot; compact output confirms equal warning counts but does not include detailed identities |
| Formula assets | PASS — six LaTeX sources, six SVGs, measured viewBox and physical dimensions, no external references |
| SVG renderer selection | PASS — diagnostic replaced PNG fallbacks with bright green images; the ArtifactTool render contained 0 green pixels, confirming it used the SVG payload |
| Text, overflow and visual alignment | PASS by full-slide render inspection; inline equations align with their prose baselines, and title/prose styling is unchanged |
| Other slides | PASS — slide XML differs only for slide 7 |
| Microsoft PowerPoint open/render/save/reopen | NOT VERIFIED — PowerPoint executable was not found in the common Office installation paths and no PowerPoint process was available |
| Equation Editor editing | NOT SUPPORTED — equations are selectable SVG pictures, not native Equation objects |

ArtifactTool emitted embedded-font metadata mismatch notices for Roboto/Open Sans during both source and pilot rendering. These notices also occur on the untouched source render. This pilot does not change the embedded fonts, title font, or prose font. The mathematical glyphs use MathJax's vector math shapes, so variables appear in mathematical italic and carry a different stroke character from Roboto prose.

## Content and editability

The rendered mathematical content is `G=(V,E)`, `V`, `E`, `(p,c)`, `p\to c`, and `A\to C\to E`. The surrounding Vietnamese prose remains native PowerPoint text. The mixed paragraphs were divided around formulas so no duplicate text equation remains under an SVG. This preserves the original meaning while allowing the prose pieces and vector equation objects to be selected independently.

The LaTeX source, formula role, point size, measured SVG geometry, output placement, fallback path and SVG hash are recorded in `math-assets/metadata.json`. The original source deck `../presentation.pptx` remains unchanged.
