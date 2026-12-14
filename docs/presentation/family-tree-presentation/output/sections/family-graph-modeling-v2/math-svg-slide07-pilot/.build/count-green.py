from PIL import Image
p='docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/.build/diagnostic-green.png';im=Image.open(p).convert('RGB');n=sum(1 for r,g,b in im.getdata() if g>220 and r<40 and b<40);print({'diagnostic_neon_green_pixels':n})
