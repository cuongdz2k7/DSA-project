from PIL import Image
p='docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/renders/before-slide-07.png'
im=Image.open(p)
for nm,box in [('sets',(150,445,1620,520)),('reason',(150,745,1450,820)),('path',(150,830,1300,900)),('def',(150,320,700,430))]:
 im.crop(box).save('docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/renders/crop-'+nm+'.png')
