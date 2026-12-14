from pathlib import Path
from lxml import etree
from zipfile import ZipFile,ZIP_DEFLATED
import json,hashlib
root=Path(__file__).resolve().parent.parent
src=root.parent/'presentation.pptx'; out=root/'presentation-svg-pilot.pptx'
meta=json.loads((root/'math-assets/metadata.json').read_text(encoding='utf-8')); formulas={f['name']:f for f in meta['formulas']}
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships','asvg':'http://schemas.microsoft.com/office/drawing/2016/SVG/main','rel':'http://schemas.openxmlformats.org/package/2006/relationships','ct':'http://schemas.openxmlformats.org/package/2006/content-types'}
q=lambda p,n:f'{{{ns[p]}}}{n}'; parser=etree.XMLParser(remove_blank_text=False); EMU_PER_PX=4762.5; EMU_PER_PT=12700; SLIDE_WIDTH=9144000
with ZipFile(src) as zin: entries={n:zin.read(n) for n in zin.namelist()}
sp='ppt/slides/slide7.xml'; rp='ppt/slides/_rels/slide7.xml.rels'; slide=etree.fromstring(entries[sp],parser); rels=etree.fromstring(entries[rp],parser); cts=etree.fromstring(entries['[Content_Types].xml'],parser); tree=slide.find('p:cSld/p:spTree',ns)
next_rid=max([int(e.get('Id')[3:]) for e in rels if e.get('Id','').startswith('rId')]+[0])+1
next_shape=max([int(e.get('id')) for e in tree.xpath('.//p:cNvPr',namespaces=ns) if e.get('id','').isdigit()]+[0])+1

def shape_by_name(name):
 found=tree.xpath(f'.//p:sp[p:nvSpPr/p:cNvPr[@name="{name}"]]',namespaces=ns)
 if len(found)!=1: raise ValueError(f'{name}: expected one shape, found {len(found)}')
 return found[0]
def make_text_clone(original,text,xpx,name,widthpx):
 global next_shape
 s=etree.fromstring(etree.tostring(original)); nv=s.find('p:nvSpPr/p:cNvPr',ns); nv.set('id',str(next_shape)); next_shape+=1; nv.set('name',name)
 xf=s.find('p:spPr/a:xfrm',ns); xf.find('a:off',ns).set('x',str(round(xpx*EMU_PER_PX))); xf.find('a:ext',ns).set('cx',str(round(widthpx*EMU_PER_PX)))
 tx=s.find('p:txBody',ns); p=tx.find('a:p',ns); ppr=p.find('a:pPr',ns); end=p.find('a:endParaRPr',ns)
 old_runs=p.findall('a:r',ns)
 if not old_runs: raise ValueError(f'no run in {name}')
 run=etree.fromstring(etree.tostring(old_runs[0])); t=run.find('a:t',ns); t.text=text
 for child in list(p):
  if child.tag not in (q('a','pPr'),q('a','endParaRPr')):p.remove(child)
 insert=1 if ppr is not None else 0; p.insert(insert,run)
 return s
def add_picture(formula_name,screen_x,screen_y,baseline_y=None,display=False):
 global next_rid,next_shape
 f=formulas[formula_name]; fid=f['id']; rid_png=f'rId{next_rid}';next_rid+=1;rid_svg=f'rId{next_rid}';next_rid+=1
 for rid,ext in ((rid_png,'png'),(rid_svg,'svg')):
  rel=etree.SubElement(rels,q('rel','Relationship'));rel.set('Id',rid);rel.set('Type','http://schemas.openxmlformats.org/officeDocument/2006/relationships/image');rel.set('Target',f'../media/{fid}.{ext}')
 pic=etree.Element(q('p','pic'));nv=etree.SubElement(pic,q('p','nvPicPr'));c=etree.SubElement(nv,q('p','cNvPr'));c.set('id',str(next_shape));next_shape+=1;c.set('name',formula_name);c.set('descr',f'LaTeX SVG {f["role"]}: {f["latex"]}')
 etree.SubElement(etree.SubElement(nv,q('p','cNvPicPr')),q('a','picLocks')).set('noChangeAspect','1');etree.SubElement(nv,q('p','nvPr'))
 bf=etree.SubElement(pic,q('p','blipFill'));blip=etree.SubElement(bf,q('a','blip'));blip.set(q('r','embed'),rid_png);el=etree.SubElement(etree.SubElement(blip,q('a','extLst')),q('a','ext'));el.set('uri','{96DAC541-7B7A-43D3-8B79-37D633B846F1}');sv=etree.SubElement(el,q('asvg','svgBlip'));sv.set(q('r','embed'),rid_svg);etree.SubElement(etree.SubElement(bf,q('a','stretch')),q('a','fillRect'))
 sppr=etree.SubElement(pic,q('p','spPr'));xf=etree.SubElement(sppr,q('a','xfrm'));off=etree.SubElement(xf,q('a','off')); ext=etree.SubElement(xf,q('a','ext'))
 x=round(screen_x*EMU_PER_PX); width=round(f['widthPt']*EMU_PER_PT); height=round(f['heightPt']*EMU_PER_PT)
 if baseline_y is not None:y=round(baseline_y*EMU_PER_PX-f['baselineFromTopPt']*EMU_PER_PT)
 else:y=round(screen_y*EMU_PER_PX)
 off.set('x',str(x));off.set('y',str(y));ext.set('cx',str(width));ext.set('cy',str(height));geom=etree.SubElement(sppr,q('a','prstGeom'));geom.set('prst','rect');etree.SubElement(geom,q('a','avLst'))
 for extn in ('svg','png'):
  path=f'ppt/media/{fid}.{extn}'; source=root/'math-assets'/f'{fid}.svg' if extn=='svg' else root/'.build'/f'{fid}-fallback.png'; entries[path]=source.read_bytes()
 f['pptxPositionEMU']={'x':x,'y':y,'cx':width,'cy':height};f['pptxPositionPx']={'x':round(x/EMU_PER_PX,3),'y':round(y/EMU_PER_PX,3),'width':round(width/EMU_PER_PX,3),'height':round(height/EMU_PER_PX,3)}
 return pic
# Replace the standalone definition with an SVG equation in the same content zone.
old=shape_by_name('s07_body_definition'); idx=tree.index(old); tree.remove(old); pic=add_picture('s07_body_definition',171,359,display=True);tree.insert(idx,pic)
# Split mixed prose/math rows into editable Roboto text fragments and baseline-aligned SVG formulas.
rows=[
 ('s07_body_sets',[
  ('math','s07_inline_v',171,496),('text',' gồm các đỉnh nhận diện bằng ID người. ',207,None),
  ('math','s07_inline_e',770,496),('text',' gồm các cặp có thứ tự ',815,None),
  ('math','s07_inline_pc',1165,496),('text','.',1265,None)]),
 ('s07_body_reason',[
  ('math','s07_inline_edge',171,804),('text',' nghĩa p là cha/mẹ của c. Đảo chiều sẽ đổi nghĩa quan hệ.',287,None)]),
 ('s07_body_path',[
  ('text','Chuỗi ',171,None),('math','s07_inline_path',262,887),('text',' diễn đạt A là tổ tiên của E qua C.',502,None)])
]
for original_name,parts in rows:
 old=shape_by_name(original_name); idx=tree.index(old); parent=old.getparent(); parent.remove(old); cursor=idx
 for i,(typ,val,x,y) in enumerate(parts):
  if typ=='math': obj=add_picture(val,x,0,baseline_y=y)
  else:
   next_x=next((entry[2] for entry in parts[i+1:] if entry[0]=='math'),None)
   width=max(40,(next_x-x-4) if next_x is not None else min(700,1240-x))
   obj=make_text_clone(old,val,x,f'{original_name}_fragment_{i+1}',width)
  tree.insert(cursor,obj);cursor+=1
# Register SVG media content type.
if not any(e.tag==q('ct','Default') and e.get('Extension','').lower()=='svg' for e in cts):
 e=etree.SubElement(cts,q('ct','Default'));e.set('Extension','svg');e.set('ContentType','image/svg+xml')
entries[sp]=etree.tostring(slide,xml_declaration=True,encoding='UTF-8',standalone=True);entries[rp]=etree.tostring(rels,xml_declaration=True,encoding='UTF-8',standalone=True);entries['[Content_Types].xml']=etree.tostring(cts,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(out,'w',ZIP_DEFLATED) as z:
 for n,b in entries.items():z.writestr(n,b)
meta['sourceSha256']=hashlib.sha256(src.read_bytes()).hexdigest();meta['outputPptx']=out.name;meta['formulas']=list(formulas.values());(root/'math-assets/metadata.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'source':str(src),'output':str(out),'slideCount':15,'slideChanged':[7],'formulaCount':len(formulas),'outputSha256':hashlib.sha256(out.read_bytes()).hexdigest()},ensure_ascii=False,indent=2))



