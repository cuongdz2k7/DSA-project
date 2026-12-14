from pathlib import Path
import re
p=Path('docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/math-assets')
for f in p.glob('*.svg'):
 s=f.read_text();print(f.name,re.search(r'<svg[^>]+>',s).group(0))
