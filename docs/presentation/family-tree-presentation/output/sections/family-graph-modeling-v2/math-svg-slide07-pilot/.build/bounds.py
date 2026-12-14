from PIL import Image
im=Image.open('docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/renders/before-slide-07.png').convert('RGB')
for nm,(x0,x1,y0,y1) in {'sets':(170,1300,440,510),'reason':(170,1150,750,820),'path':(170,1100,830,900)}.items():
 pts=[(x,y) for y in range(y0,y1) for x in range(x0,x1) if max(im.getpixel((x,y)))<100]
 print(nm,min(x for x,y in pts),max(x for x,y in pts),min(y for x,y in pts),max(y for x,y in pts))
