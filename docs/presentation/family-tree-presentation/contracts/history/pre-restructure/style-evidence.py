from pathlib import Path
import json,zipfile,collections
from lxml import etree as E
o=Path(__file__).resolve().parent
ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main'}
def tree(e):
    return (e.tag,tuple(sorted(e.attrib.items())),e.text or '',tuple(tree(c) for c in e))
with zipfile.ZipFile(o.parents[1]/'docs/presentation/templates/Invoice Theme for SME by Slidesgo.pptx') as z,zipfile.ZipFile(o/'base_template.pptx') as b:
    result={}
    for n in z.namelist():
        if not n.endswith('.xml'):continue
        if n.startswith('ppt/slideLayouts/slideLayout') or n.startswith('ppt/slideMasters/slideMaster'):
            root=E.fromstring(z.read(n)); rows=[]
            for s in root.xpath('//p:sp[p:nvSpPr/p:nvPr/p:ph]',namespaces=ns):
                ph=s.xpath('p:nvSpPr/p:nvPr/p:ph',namespaces=ns)[0]
                levels=s.xpath('p:txBody/a:lstStyle/a:lvl1pPr',namespaces=ns)
                rows.append({'ph':dict(ph.attrib),'level1':E.tostring(levels[0]).decode().split('>')[0] if levels else None,'properties':[(E.QName(e).localname,dict(e.attrib)) for e in s.xpath('p:txBody/a:lstStyle/a:lvl1pPr//*',namespaces=ns)],'body_properties':[dict(e.attrib) for e in s.xpath('p:txBody/a:bodyPr',namespaces=ns)]})
            result[n]={'name':root.xpath('string(p:cSld/@name)',namespaces=ns),'ph_styles':rows,'master_styles':[(E.QName(e).localname,dict(e.attrib)) for e in root.xpath('p:txStyles/*/a:lvl1pPr//*',namespaces=ns)],'semantic_equal_base':tree(root)==tree(E.fromstring(b.read(n))) if n in b.namelist() else False}
    (o/'inheritance-evidence.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
    for n in ['ppt/slideMasters/slideMaster1.xml','ppt/slideLayouts/slideLayout1.xml','ppt/slideLayouts/slideLayout2.xml','ppt/slideLayouts/slideLayout5.xml','ppt/slideLayouts/slideLayout18.xml','ppt/slideLayouts/slideLayout19.xml']:
        print(n,json.dumps(result[n],ensure_ascii=False))
    print('SEMANTIC_MISMATCH',[n for n,r in result.items() if not r['semantic_equal_base']])
    print('FONTS-COLORS-SLIDE',E.fromstring(z.read('ppt/slides/slide37.xml')).xpath('//a:t/text()',namespaces=ns))
