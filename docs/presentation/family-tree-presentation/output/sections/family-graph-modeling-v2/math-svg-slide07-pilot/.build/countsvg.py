from pathlib import Path
for f in Path('docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/math-assets').glob('*.svg'):
 s=f.read_text();print(f.name,'svg opens',s.count('<svg'),'closes',s.count('</svg>'),'latex',s.count('data-latex='))
