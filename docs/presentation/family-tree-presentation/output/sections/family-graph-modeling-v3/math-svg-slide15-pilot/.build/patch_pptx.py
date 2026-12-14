from pathlib import Path
from lxml import etree
from zipfile import ZipFile, ZIP_DEFLATED
import json, hashlib, shutil
root=Path(__file__).resolve().parent.parent
src=(root.parent/'.build/r4/output/finalized.pptx').resolve()
out=root/'presentation-svg-pilot.pptx'
meta=json.loads((root/'math-assets/metadata.json').read_text(encoding='utf-8'))
formula={x['name']:x for x in meta['formulas']}
baseEMU=9525
ns={
 'p':'http://schemas.openxmlformats.org/presentationml/2006/main',
 'a':'http://schemas.openxmlformats.org/drawingml/2006/main',
 'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
 'asvg':'http://schemas.microsoft.com/office/drawing/2016/SVG/main',
 'mc':'http://schemas.openxmlformats.org/markup-compatibility/2006',
 'rel':'http://schemas.openxmlformats.org/package/2006/relationships',
 'ct':'http://schemas.openxmlformats.org/package/2006/content-types'
}
q=lambda prefix,name:f'{{{ns[prefix]}}}{name}'
PARSER=etree.XMLParser(remove_blank_text=False)
with ZipFile(src,'r') as zin:
 entries={n:zin.read(n) for n in zin.namelist()}
slidepart='ppt/slides/slide15.xml'; relpart='ppt/slides/_rels/slide15.xml.rels'
slide=etree.fromstring(entries[slidepart],PARSER)
rels=etree.fromstring(entries[relpart],PARSER)
content=etree.fromstring(entries['[Content_Types].xml'],PARSER)
spTree=slide.find('p:cSld/p:spTree',ns)
relsRoot=rels
nextRid=max([int(x.get('Id')[3:]) for x in relsRoot if x.get('Id','').startswith('rId')]+[0])+1
# Reflow only line breaks in the two prose rows so the inline SVGs follow the full phrase without overlapping the text bounding boxes.
for body_name,parts,width_px in [('s15_body_rows_explanation',['Mỗi đỉnh có một','phần quản lý danh sách.'],195.0),('s15_body_entries_explanation',['Mỗi cạnh góp đúng một','mục; tổng mục kề bằng số cạnh.'],255.0)]:
 shape=slide.xpath(f'.//p:sp[p:nvSpPr/p:cNvPr[@name=\"{body_name}\"]]',namespaces=ns)
 if len(shape)!=1:raise RuntimeError(f'Expected one prose shape for {body_name}, found {len(shape)}')
 texts=shape[0].findall('.//a:t',ns)
 if len(texts)!=2:raise RuntimeError(f'Expected two line text runs for {body_name}, found {len(texts)}')
 for t,value in zip(texts,parts):t.text=value
 shape[0].find('p:spPr/a:xfrm/a:ext',ns).set('cx',str(int(round(width_px*baseEMU))))
existing_names={}
for wrapper in spTree:
 for shape in wrapper.xpath('.//p:sp',namespaces=ns):
  nv=shape.find('.//p:cNvPr',ns)
  if nv is not None and nv.get('name') in formula:
   if wrapper.tag==q('mc','AlternateContent'):
    choice=wrapper.find('mc:Choice/p:sp',ns)
    existing_names[nv.get('name')]=(wrapper,choice)
   else:existing_names[nv.get('name')]=(wrapper,shape)
for name,f in formula.items():
 pair=existing_names.get(name)
 if pair is None: raise RuntimeError(f'Missing source math object: {name}')
 wrapper,old=pair
 sppr=old.find('p:spPr',ns); off=sppr.find('a:xfrm/a:off',ns); ext=sppr.find('a:xfrm/a:ext',ns)
 old_x,old_y,old_cx,old_cy=map(int,[off.get('x'),off.get('y'),ext.get('cx'),ext.get('cy')])
 width=int(round(f['widthPt']*12700)); height=int(round(f['heightPt']*12700))
 if f['role']=='INLINE_MATH':
  x_px=596.6 if name.endswith('rows_cost') else 656.6
  baseline_px=287.5 if name.endswith('rows_cost') else 358.5
  x=int(round(x_px*baseEMU)); y=int(round(baseline_px*baseEMU-f['baselineFromTopPt']*12700))
 else:
  x=old_x+(old_cx-width)//2; y=old_y+(old_cy-height)//2
 if x<0 or y<0: raise RuntimeError(f'negative geometry for {name}')
 rid_png=f'rId{nextRid}'; nextRid+=1; rid_svg=f'rId{nextRid}'; nextRid+=1
 for rid,extn in ((rid_png,'png'),(rid_svg,'svg')):
  rel=etree.SubElement(relsRoot,q('rel','Relationship'))
  rel.set('Id',rid);rel.set('Type','http://schemas.openxmlformats.org/officeDocument/2006/relationships/image')
  rel.set('Target',f'../media/{f["id"]}.{extn}')
 pic=etree.Element(q('p','pic'))
 nv=etree.SubElement(pic,q('p','nvPicPr'))
 c=etree.SubElement(nv,q('p','cNvPr'));c.set('id',old.find('.//p:cNvPr',ns).get('id'));c.set('name',name);c.set('descr',f'LaTeX SVG {f["role"]}: {f["latex"]}')
 piclocks=etree.SubElement(etree.SubElement(nv,q('p','cNvPicPr')),q('a','picLocks'));piclocks.set('noChangeAspect','1')
 etree.SubElement(nv,q('p','nvPr'))
 bf=etree.SubElement(pic,q('p','blipFill'));blip=etree.SubElement(bf,q('a','blip'));blip.set(q('r','embed'),rid_png)
 extlst=etree.SubElement(blip,q('a','extLst'));ex=etree.SubElement(extlst,q('a','ext'));ex.set('uri','{96DAC541-7B7A-43D3-8B79-37D633B846F1}')
 svgb=etree.SubElement(ex,q('asvg','svgBlip'));svgb.set(q('r','embed'),rid_svg)
 stretch=etree.SubElement(bf,q('a','stretch'));etree.SubElement(stretch,q('a','fillRect'))
 sp=etree.SubElement(pic,q('p','spPr'));xf=etree.SubElement(sp,q('a','xfrm'));o=etree.SubElement(xf,q('a','off'));o.set('x',str(x));o.set('y',str(y));e=etree.SubElement(xf,q('a','ext'));e.set('cx',str(width));e.set('cy',str(height))
 geom=etree.SubElement(sp,q('a','prstGeom'));geom.set('prst','rect');etree.SubElement(geom,q('a','avLst'))
 idx=spTree.index(wrapper);spTree.remove(wrapper);spTree.insert(idx,pic)
 f['pptxPositionEMU']={'x':x,'y':y,'cx':width,'cy':height}
 f['pptxPositionPx']={'x':round(x/baseEMU,4),'y':round(y/baseEMU,4),'width':round(width/baseEMU,4),'height':round(height/baseEMU,4)}
 # Only the vector SVG and its preview fallback are embedded for this math object.
 for extn in ('svg','png'):
  media=f'ppt/media/{f["id"]}.{extn}'
  source=root/'math-assets'/f'{f["id"]}.svg' if extn=='svg' else root/'.build'/f'{f["id"]}-fallback.png'
  entries[media]=source.read_bytes()
# Register SVG media type once.
if not any(x.tag==q('ct','Default') and x.get('Extension','').lower()=='svg' for x in content):
 d=etree.SubElement(content,q('ct','Default'));d.set('Extension','svg');d.set('ContentType','image/svg+xml')
entries[slidepart]=etree.tostring(slide,xml_declaration=True,encoding='UTF-8',standalone=True)
entries[relpart]=etree.tostring(rels,xml_declaration=True,encoding='UTF-8',standalone=True)
entries['[Content_Types].xml']=etree.tostring(content,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(out,'w',ZIP_DEFLATED) as zout:
 for name,data in entries.items():zout.writestr(name,data)
# Update metadata with placed physical geometry for reproducible placement.
(root/'math-assets/metadata.json').write_text(json.dumps({k:v for k,v in meta.items() if k!='formulas'}|{'formulas':list(formula.values()),'sourcePptx':'Family Graph Modeling v3 finalized copy','sourceSha256':hashlib.sha256(src.read_bytes()).hexdigest(),'outputPptx':out.name},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'input':str(src),'output':str(out),'formulaAssets':len(formula),'onlySlideModified':15,'outputSha256':hashlib.sha256(out.read_bytes()).hexdigest()},indent=2))

