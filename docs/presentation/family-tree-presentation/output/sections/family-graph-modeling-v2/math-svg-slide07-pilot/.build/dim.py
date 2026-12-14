from PIL import Image
for f in ['before-slide-07.png','after-slide-07.png']:
 p='docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/renders/'+f; im=Image.open(p);print(f,im.size)
