from pathlib import Path
from zipfile import ZipFile
from lxml import etree
import sys
sys.stdout.reconfigure(encoding='utf-8')
src=Path(__file__).resolve().parent/'r4/output/finalized.pptx'
NS={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
with ZipFile(src) as z:
 for i in range(1,16):
  root=etree.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
  for sh in root.xpath('.//p:sp[.//a:t]',namespaces=NS):
   nv=sh.find('.//p:cNvPr',NS); name=nv.get('name')
   if name and (name in {'s08_body_prompt','s12_body_implementation','s12_body_pseudocode','s12_body_source','s13_body_prompt__code_03','s14_body_prompt__code_04','s14_body_prompt__code_06','s14_body_rule__code_03'}):
    print(f'--- slide{i} {name} ---')
    print(etree.tostring(sh.find('p:txBody',NS),encoding='unicode',pretty_print=True))
  for gf in root.xpath('.//p:graphicFrame[a:graphic/a:graphicData/a:tbl]',namespaces=NS):
   t=gf.find('.//a:tbl',NS)
   values=t.xpath('.//a:tc',namespaces=NS)
   if any('∅' in ''.join(tc.xpath('.//a:t/text()',namespaces=NS)) or 'children' in ''.join(tc.xpath('.//a:t/text()',namespaces=NS)) or 'parents' in ''.join(tc.xpath('.//a:t/text()',namespaces=NS)) for tc in values):
    print(f'--- slide{i} table ---')
    print(etree.tostring(gf,encoding='unicode',pretty_print=True))
