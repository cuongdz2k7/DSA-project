import zipfile,lxml.etree as E
p='docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/presentation.pptx'; z=zipfile.ZipFile(p)
n={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main'};r=E.fromstring(z.read('ppt/slides/slide7.xml'))
for s in r.xpath('.//p:sp[.//a:t]',namespaces=n):
 name=s.find('.//p:cNvPr',n).get('name'); off=s.find('p:spPr/a:xfrm/a:off',n); ext=s.find('p:spPr/a:xfrm/a:ext',n)
 print('\n',name, (off.attrib if off is not None else None),(ext.attrib if ext is not None else None))
 print([t.text for t in s.xpath('.//a:t',namespaces=n)])
 print('sizes',[x.get('sz') for x in s.xpath('.//a:rPr|.//a:defRPr',namespaces=n)])
