from pathlib import Path
import zipfile,copy,xml.etree.ElementTree as E
r=Path(__file__).resolve().parent
N={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','a14':'http://schemas.microsoft.com/office/drawing/2010/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','mc':'http://schemas.openxmlformats.org/markup-compatibility/2006'}
for k,v in N.items():E.register_namespace(k,v)
q=lambda p:f'{{{N[p.split(":")[0]]}}}{p.split(":")[1]}'
source=r.parent.parent/'family-graph-modeling-v2/presentation.pptx'
with zipfile.ZipFile(source) as z:
 t=E.fromstring(z.read('ppt/slides/slide7.xml'));st=t.find('p:cSld/p:spTree',N)
 sp=next(s for s in st.findall('p:sp',N) if s.find('p:nvSpPr/p:cNvPr',N).get('name')=='s07_body_definition')
 fallback=copy.deepcopy(sp)
 for rp in fallback.findall('.//a:rPr',N):
  for f in rp.findall('a:latin',N):f.set('typeface','Cambria Math')
 for tx in fallback.findall('.//a:t',N):tx.text='𝐺 = (𝑉, 𝐸)'
 para=sp.find('p:txBody/a:p',N)
 for c in list(para):
  if c.tag!=q('a:pPr'):para.remove(c)
 a14=E.SubElement(para,q('a14:m'));om=E.SubElement(a14,q('m:oMath'))
 for text in ['𝐺', ' = (', '𝑉', ', ', '𝐸', ')']:
  run=E.SubElement(om,q('m:r'));pr=E.SubElement(run,q('a:rPr'),{'sz':'2000'});E.SubElement(pr,q('a:latin'),{'typeface':'Cambria Math'});E.SubElement(run,q('m:t')).text=text
 ac=E.Element(q('mc:AlternateContent'));choice=E.SubElement(ac,q('mc:Choice'),{'Requires':'a14'});choice.append(copy.deepcopy(sp));E.SubElement(ac,q('mc:Fallback')).append(fallback)
 ix=list(st).index(sp);st.remove(sp);st.insert(ix,ac)
 # Declare prefix for Requires; this QName occurs in actual equation as well.
 with zipfile.ZipFile(r/'probe-native-math.pptx','w',zipfile.ZIP_DEFLATED) as out:
  for inf in z.infolist():out.writestr(inf,E.tostring(t,encoding='utf-8',xml_declaration=True) if inf.filename=='ppt/slides/slide7.xml' else z.read(inf.filename))
print('Created native OMML Choice plus editable text fallback probe')
