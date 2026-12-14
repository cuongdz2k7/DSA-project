from PIL import Image
p='docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/renders/before-slide-07.png'; im=Image.open(p).convert('RGB')
for nm,(y0,y1) in {'sets':(460,510),'reason':(760,810),'path':(845,895)}.items():
 xs=[]
 for x in range(im.width):
  if any(max(im.getpixel((x,y)))<100 for y in range(y0,y1)):xs.append(x)
 runs=[]
 for x in xs:
  if not runs or x>runs[-1][-1]+1:runs.append([x])
  else:runs[-1].append(x)
 print(nm,[(a[0],a[-1]) for a in runs if len(a)>1])
