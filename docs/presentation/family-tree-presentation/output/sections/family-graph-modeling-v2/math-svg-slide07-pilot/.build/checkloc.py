import json
m=json.load(open('docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/math-assets/metadata.json'))
for f in m['formulas']:print(f['name'],f.get('pptxPositionPx'))
