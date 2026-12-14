from pathlib import Path
from zipfile import ZipFile
from lxml import etree
import re, json

root=Path(__file__).resolve().parent
source=root/'r4/output/finalized.pptx'
NS={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
items=[]
with ZipFile(source) as z:
    for i in range(1,16):
        s=etree.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
        shapes=[]
        for sp in s.xpath('.//p:sp[.//a:t]',namespaces=NS):
            name=sp.find('.//p:cNvPr',NS).get('name')
            text=''.join(sp.xpath('.//a:t/text()',namespaces=NS))
            xf=sp.find('p:spPr/a:xfrm',NS)
            if xf is None: geom=None
            else:
                off,ext=xf.find('a:off',NS),xf.find('a:ext',NS)
                geom=[int(off.get('x')),int(off.get('y')),int(ext.get('cx')),int(ext.get('cy'))]
            fonts=[]
            for r in sp.xpath('.//a:r',namespaces=NS):
                t=''.join(r.xpath('./a:t/text()',namespaces=NS)); rp=r.find('a:rPr',NS)
                fonts.append({'t':t,'latin':rp.find('a:latin',NS).get('typeface') if rp is not None and rp.find('a:latin',NS) is not None else None,'sz':rp.get('sz') if rp is not None else None,'b':rp.get('b') if rp is not None else None})
            shapes.append({'name':name,'text':text,'geom':geom,'runs':fonts})
        pics=[]
        for pic in s.xpath('.//p:pic',namespaces=NS):
            nv=pic.find('p:nvPicPr/p:cNvPr',NS);name=nv.get('name');desc=nv.get('descr')
            pics.append({'name':name,'descr':desc})
        items.append({'slide':i,'shapes':shapes,'pictures':pics})
print(json.dumps(items,ensure_ascii=True,indent=2))
