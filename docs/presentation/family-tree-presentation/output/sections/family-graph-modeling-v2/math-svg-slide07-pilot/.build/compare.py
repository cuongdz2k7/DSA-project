from pathlib import Path
import re
for f in Path('docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v3/math-svg-slide15-pilot/math-assets').glob('*.svg'):
 s=f.read_text(); print(f.name, s.count('<svg'), re.search(r'<svg[^>]+>',s).group(0), s.count('data-mml-node='))
