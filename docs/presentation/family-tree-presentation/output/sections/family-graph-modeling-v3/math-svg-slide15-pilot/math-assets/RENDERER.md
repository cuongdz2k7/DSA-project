# Math SVG renderer

- Engine: MathJax 4.1.3, TeX input + SVG output.
- LaTeX source is stored in `metadata.json` and in each SVG `data-latex` attribute.
- SVG uses self-contained path geometry; no remote fonts or external references.
- `metadata.json` records role, point size, viewBox, physical size, baseline metric, SVG hash, and PPTX position.
- The PPTX embeds the SVG as its vector payload and a 4× PNG compatibility fallback.
- SVG vector image objects are not PowerPoint Equation Editor objects.
