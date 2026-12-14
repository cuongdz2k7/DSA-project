from PIL import Image
p='docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/renders/after-slide-07.png'; im=Image.open(p)
for n,b in {'top':(100,320,600,435),'sets':(150,440,1450,525),'reason':(150,760,1250,820),'path':(150,840,1100,900)}.items():im.crop(b).save('docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/renders/after-'+n+'.png')
