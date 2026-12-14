import json,collections
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
o=Path(__file__).resolve().parent
d=json.loads((o/'pptx-evidence.json').read_text(encoding='utf-8'))
for start in range(0,52,12):
    items=list(range(start+1,min(start+13,53))); canvas=Image.new('RGB',(1200,215*((len(items)+2)//3)),'#eeeeee'); draw=ImageDraw.Draw(canvas)
    for j,n in enumerate(items):
        im=Image.open(o/f'slide_screenshots/slide_{n:03d}.png').convert('RGB'); im.thumbnail((390,190)); x=(j%3)*400; y=(j//3)*215
        canvas.paste(im,(x,y+20)); draw.text((x+8,y+3),f'Slide {n}',fill='black')
    canvas.save(o/f'contact-sheet-{start//12+1}.png')
for s in d['slides'][:38]:
    runs=collections.Counter((r['font'],r['size_pt'],r['bold']) for r in s['runs'])
    print(s['slide'],s['title'], 'fonts',runs.most_common(5),'pictures',s['pictures'],'charts',s['charts'],'tables',s['tables'])
for l in d['layouts']:
    print('LAYOUT',l['index'],l['name'],'master',l['master'],'shapes',l['shapes'],'PH',l['placeholders'],'RUN',l['runs'][:3])
