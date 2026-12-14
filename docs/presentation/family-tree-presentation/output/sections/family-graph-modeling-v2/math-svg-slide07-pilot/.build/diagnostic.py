from zipfile import ZipFile,ZIP_DEFLATED
from pathlib import Path
from PIL import Image
src=Path('docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot/presentation-svg-pilot.pptx');out=src.parent/'.build/diagnostic-green-fallback.pptx'
with ZipFile(src) as zi:
 with ZipFile(out,'w',ZIP_DEFLATED) as zo:
  for n in zi.namelist():
   b=zi.read(n)
   if n.startswith('ppt/media/math-') and n.endswith('.png'):
    im=Image.new('RGB',(1000,300),(0,255,0));import io;x=io.BytesIO();im.save(x,format='PNG');b=x.getvalue()
   zo.writestr(n,b)
print(out)
