from pathlib import Path
import hashlib,json
r=Path('docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot')
q=json.loads((r/'qa-report.json').read_text());m=json.loads((r/'math-assets/metadata.json').read_text());p=r/'presentation-svg-pilot.pptx'
print('pptx_current',hashlib.sha256(p.read_bytes()).hexdigest());print('qa_pptx',q['output']['sha256']);print('meta_source',m.get('sourceSha256'));print('current_formula_positions',[f.get('pptxPositionPx') for f in m['formulas']]);print('render_sizes',[(x,Path(r/'renders'/x).stat().st_size) for x in ['before-slide-07.png','after-slide-07.png','before-after-slide-07.png']])
