from zipfile import ZipFile
from lxml import etree
import sys
p=sys.argv[1];z=ZipFile(p);r=etree.fromstring(z.read('ppt/slides/slide7.xml'));ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
for s in r.xpath('.//p:sp[.//a:t]',namespaces=ns):
 n=s.find('.//p:cNvPr',ns).get('name');
 if 'fragment' in n:
  xf=s.find('p:spPr/a:xfrm',ns);off=xf.find('a:off',ns);ext=xf.find('a:ext',ns);bp=s.find('p:txBody/a:bodyPr',ns);pp=s.find('p:txBody/a:p/a:pPr',ns)
  print(n,'text='+''.join(s.xpath('.//a:t/text()',namespaces=ns)),'x',off.get('x'),'y',off.get('y'),'cx',ext.get('cx'),'cy',ext.get('cy'),'bodyPr',etree.tostring(bp,encoding='unicode'),'pPr',etree.tostring(pp,encoding='unicode') if pp is not None else None)
