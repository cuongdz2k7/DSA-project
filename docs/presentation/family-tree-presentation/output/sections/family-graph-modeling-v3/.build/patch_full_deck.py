from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree
import json, hashlib, shutil, re, posixpath

root=Path(__file__).resolve().parent.parent
out_root=root/'math-svg-full-deck-v1'
base=root/'math-svg-slide15-pilot/presentation-svg-pilot.pptx'
out=out_root/'presentation-latex-svg-v1.pptx'
manifest=json.loads((out_root/'math-manifest.json').read_text(encoding='utf-8'))
formulas=manifest['math']
by_slide={}
by_name={f['name']:f for f in formulas if f['slide']!=6 and f.get('kind')!='table-cell'}
table_formulas=[f for f in formulas if f.get('kind')=='table-cell']
NS={
 'p':'http://schemas.openxmlformats.org/presentationml/2006/main',
 'a':'http://schemas.openxmlformats.org/drawingml/2006/main',
 'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
 'asvg':'http://schemas.microsoft.com/office/drawing/2016/SVG/main',
 'rel':'http://schemas.openxmlformats.org/package/2006/relationships',
 'ct':'http://schemas.openxmlformats.org/package/2006/content-types',
 'mc':'http://schemas.openxmlformats.org/markup-compatibility/2006',
}
q=lambda prefix,name:f'{{{NS[prefix]}}}{name}'
EMU_PER_PX=9525
EMU_PER_PT=12700
SLIDE_W=9144000
SLIDE_H=5143500
parser=etree.XMLParser(remove_blank_text=False)

with ZipFile(base) as z:
 entries={n:z.read(n) for n in z.namelist()}

slides={}; rels={}; trees={}; rel_next={}; shape_next={}
modified_slides=set()
relationship_modified=set()
content_types_modified=False
for i in range(1,16):
 part=f'ppt/slides/slide{i}.xml'; relpart=f'ppt/slides/_rels/slide{i}.xml.rels'
 slides[i]=etree.fromstring(entries[part],parser); rels[i]=etree.fromstring(entries[relpart],parser)
 trees[i]=slides[i].find('p:cSld/p:spTree',NS)
 rel_next[i]=max([int(e.get('Id')[3:]) for e in rels[i] if e.get('Id','').startswith('rId')]+[0])+1
 shape_next[i]=max([int(e.get('id')) for e in trees[i].xpath('.//p:cNvPr',namespaces=NS) if e.get('id','').isdigit()]+[0])+1

def shape_by_name(slide_no,name):
 nodes=slides[slide_no].xpath('.//p:sp[p:nvSpPr/p:cNvPr[@name=$n]]',namespaces=NS,n=name)
 if not nodes: raise ValueError(f'slide {slide_no} {name}: not found')
 if len(nodes)==1:return nodes[0]
 choices=[n for n in nodes if n.getparent() is not None and n.getparent().tag==q('mc','Choice')]
 if len(choices)==1:return choices[0]
 direct=[n for n in nodes if n.getparent() is not None and n.getparent().tag==q('p','spTree')]
 if len(direct)==1:return direct[0]
 raise ValueError(f'slide {slide_no} {name}: ambiguous {len(nodes)} nodes, choices={len(choices)}, direct={len(direct)}')

def get_geom(shape):
 xfrm=shape.find('p:spPr/a:xfrm',NS)
 off=xfrm.find('a:off',NS); ext=xfrm.find('a:ext',NS)
 return xfrm,off,ext,tuple(map(int,[off.get('x'),off.get('y'),ext.get('cx'),ext.get('cy')]))

def get_text(shape): return ''.join(shape.xpath('.//a:t/text()',namespaces=NS))

def set_text(shape,text):
 tx=shape.find('p:txBody',NS); p=tx.find('a:p',NS)
 ppr=p.find('a:pPr',NS); end=p.find('a:endParaRPr',NS)
 for child in list(p):
  if child.tag not in (q('a','pPr'),q('a','endParaRPr')): p.remove(child)
 run=etree.Element(q('a','r'))
 rp=etree.SubElement(run,q('a','rPr'))
 rp.set('lang','vi-VN'); rp.set('sz','1200')
 for tag in ('latin','ea','cs'):
  etree.SubElement(rp,q('a',tag)).set('typeface','Roboto')
 t=etree.SubElement(run,q('a','t'));t.text=text
 idx=1 if ppr is not None else 0;p.insert(idx,run)
 if end is not None and end.get('sz') is None:end.set('sz','1200')

def relationship(slide_no,f):
 relationship_modified.add(slide_no)
 id_png=f'rId{rel_next[slide_no]}';rel_next[slide_no]+=1
 id_svg=f'rId{rel_next[slide_no]}';rel_next[slide_no]+=1
 for rid,ext in ((id_png,'png'),(id_svg,'svg')):
  rel=etree.SubElement(rels[slide_no],q('rel','Relationship'))
  rel.set('Id',rid);rel.set('Type','http://schemas.openxmlformats.org/officeDocument/2006/relationships/image')
  rel.set('Target',f'../media/{f["id"]}.{ext}')
 return id_png,id_svg

def make_picture(slide_no,f,x,y):
 id_png,id_svg=relationship(slide_no,f)
 pic=etree.Element(q('p','pic'))
 nv=etree.SubElement(pic,q('p','nvPicPr'));c=etree.SubElement(nv,q('p','cNvPr'))
 c.set('id',str(shape_next[slide_no]));shape_next[slide_no]+=1
 c.set('name',f['name']);c.set('descr',f'LaTeX SVG {f["role"]}: {f["latex"]}')
 locks=etree.SubElement(etree.SubElement(nv,q('p','cNvPicPr')),q('a','picLocks'));locks.set('noChangeAspect','1')
 etree.SubElement(nv,q('p','nvPr'))
 bf=etree.SubElement(pic,q('p','blipFill'));blip=etree.SubElement(bf,q('a','blip'));blip.set(q('r','embed'),id_png)
 extlst=etree.SubElement(blip,q('a','extLst'));ex=etree.SubElement(extlst,q('a','ext'));ex.set('uri','{96DAC541-7B7A-43D3-8B79-37D633B846F1}')
 etree.SubElement(ex,q('asvg','svgBlip')).set(q('r','embed'),id_svg)
 etree.SubElement(etree.SubElement(bf,q('a','stretch')),q('a','fillRect'))
 sppr=etree.SubElement(pic,q('p','spPr'));xf=etree.SubElement(sppr,q('a','xfrm'))
 off=etree.SubElement(xf,q('a','off'));off.set('x',str(int(x)));off.set('y',str(int(y)))
 ext=etree.SubElement(xf,q('a','ext'));cx=round(f['widthPt']*EMU_PER_PT);cy=round(f['heightPt']*EMU_PER_PT)
 ext.set('cx',str(cx));ext.set('cy',str(cy))
 geom=etree.SubElement(sppr,q('a','prstGeom'));geom.set('prst','rect');etree.SubElement(geom,q('a','avLst'))
 f['pptxPositionEMU']={'x':int(x),'y':int(y),'cx':cx,'cy':cy}
 f['pptxPositionPx']={'x':round(x/EMU_PER_PX,3),'y':round(y/EMU_PER_PX,3),'width':round(cx/EMU_PER_PX,3),'height':round(cy/EMU_PER_PX,3)}
 for extn in ('svg','png'):
  path=f'ppt/media/{f["id"]}.{extn}'
  src=out_root/'math-assets'/f'{f["id"]}.svg' if extn=='svg' else out_root/'.build'/f'{f["id"]}-fallback.png'
  entries[path]=src.read_bytes()
 return pic

def replace_shape_with_picture(slide_no,f,x=None,baseline_px=None,center_x=False,center_y=False):
 modified_slides.add(slide_no)
 old=shape_by_name(slide_no,f['name']); wrapper=old
 parent=old.getparent()
 if parent.tag==q('mc','Choice') and parent.getparent() is not None:wrapper=parent.getparent()
 idx=trees[slide_no].index(wrapper)
 _,off,ext,(old_x,old_y,old_w,old_h)=get_geom(old)
 width=round(f['widthPt']*EMU_PER_PT);height=round(f['heightPt']*EMU_PER_PT)
 if x is None:
  ppr=old.find('p:txBody/a:p/a:pPr',NS);align=ppr.get('algn') if ppr is not None else 'l'
  x=old_x+(old_w-width)//2 if align in ('ctr','center') or center_x else old_x
 if baseline_px is not None:
  y=round(baseline_px*EMU_PER_PX-f['baselineFromTopPt']*EMU_PER_PT)
 else:
  y=old_y+(old_h-height)//2 if center_y or f['role']!='INLINE_MATH' else old_y
 pic=make_picture(slide_no,f,x,y)
 trees[slide_no].remove(wrapper);trees[slide_no].insert(idx,pic)
 return pic

# Reflow mixed math/prose rows by their text fragments so MathJax-sized formulas
# receive real width and following editable fragments move without wrapping.
groups=[
 ['s04_body_criterion__prose_01','s04_body_criterion__math_02','s04_body_criterion__prose_03'],
 ['s05_body_conclusion__prose_08','s05_body_conclusion__math_09','s05_body_conclusion__prose_10'],
 ['s08_body_edges__prose_01','s08_body_edges__math_02','s08_body_edges__prose_03','s08_body_edges__math_04','s08_body_edges__prose_05','s08_body_edges__math_06','s08_body_edges__prose_07'],
 ['s10_body_prompt__prose_01','s10_body_prompt__math_02','s10_body_prompt__prose_03'],
 ['s11_body_prompt__prose_01','s11_body_prompt__math_02','s11_body_prompt__prose_03'],
 ['s11_body_undirected__math_01','s11_body_undirected__prose_02'],
 ['s13_body_prompt__math_01','s13_body_prompt__prose_02','s13_body_prompt__code_03','s13_body_prompt__prose_04'],
 ['s13_body_reason__math_01','s13_body_reason__prose_02','s13_body_reason__math_03','s13_body_reason__prose_04','s13_body_reason__data_label_05','s13_body_reason__prose_06'],
 ['s14_body_prompt__prose_01','s14_body_prompt__math_02','s14_body_prompt__prose_03','s14_body_prompt__code_04','s14_body_prompt__prose_05','s14_body_prompt__code_06','s14_body_prompt__prose_07'],
 ['s14_body_rule__math_01','s14_body_rule__prose_02','s14_body_rule__code_03','s14_body_rule__prose_04'],
]
group_x={}
for group in groups:
 slide_no=int(group[0][1:3])
 modified_slides.add(slide_no)
 shapes=[(name,shape_by_name(slide_no,name)) for name in group]
 start_x=get_geom(shapes[0][1])[3][0];cursor=start_x
 y=get_geom(shapes[0][1])[3][1];h=get_geom(shapes[0][1])[3][3]
 baseline_px=y/EMU_PER_PX+h/EMU_PER_PX-3.5
 for name,sh in shapes:
  _,off,ext,(ox,oy,ow,oh)=get_geom(sh)
  if name in by_name:
   f=by_name[name];group_x[name]={'x':cursor,'baseline_px':baseline_px}
   cursor+=round(f['widthPt']*EMU_PER_PT)
  else:
   off.set('x',str(cursor));cursor+=ow

# Replace classified equation text shapes, keeping display equations centered
# in their established zones and inline rows on their measured text baselines.
for f in formulas:
 if f.get('kind') in ('table-cell','inline-split'):continue
 s=f['slide'];name=f['name']
 if name in group_x:
  replace_shape_with_picture(s,f,x=group_x[name]['x'],baseline_px=group_x[name]['baseline_px'])
 elif s==9 and name in {'s09_body_paths__math_03','s09_body_paths__math_06'}:
  sh=shape_by_name(s,name);_,_,_,(ox,oy,ow,oh)=get_geom(sh)
  x=round(209*EMU_PER_PX);baseline_px=oy/EMU_PER_PX+oh/EMU_PER_PX-3.5
  replace_shape_with_picture(s,f,x=x,baseline_px=baseline_px)
 elif s==7 and f['role']=='INLINE_MATH':
  sh=shape_by_name(s,name);_,_,_,(ox,oy,ow,oh)=get_geom(sh)
  x=ox+(ow-round(f['widthPt']*EMU_PER_PT))//2
  baseline=oy/EMU_PER_PX+oh/EMU_PER_PX/2+5
  replace_shape_with_picture(s,f,x=x,baseline_px=baseline)
 else:
  replace_shape_with_picture(s,f)

# Replace the parent-to-child arrow embedded in slide 6 prose with an inline SVG.
f=next(x for x in formulas if x.get('kind')=='inline-split')
slide_no=6; modified_slides.add(slide_no); old=shape_by_name(slide_no,'s06_body_prompt'); original_text=get_text(old)
if original_text.count('→')!=1:raise ValueError(f'Expected one arrow in slide 6 prompt: {original_text}')
prefix,suffix=original_text.split('→')
_,off,ext,(ox,oy,ow,oh)=get_geom(old);right=ox+ow
arrow_x=round(553*EMU_PER_PX);formula_width=round(f['widthPt']*EMU_PER_PT)
suffix_shape=etree.fromstring(etree.tostring(old));nv=suffix_shape.find('p:nvSpPr/p:cNvPr',NS)
nv.set('id',str(shape_next[slide_no]));shape_next[slide_no]+=1;nv.set('name','s06_body_prompt_prose_suffix')
set_text(old,prefix);set_text(suffix_shape,suffix)
old.find('p:spPr/a:xfrm/a:ext',NS).set('cx',str(arrow_x-ox))
suffix_off=suffix_shape.find('p:spPr/a:xfrm/a:off',NS);suffix_ext=suffix_shape.find('p:spPr/a:xfrm/a:ext',NS)
suffix_x=arrow_x+formula_width+round(3*EMU_PER_PX);suffix_off.set('x',str(suffix_x));suffix_ext.set('cx',str(right-suffix_x))
baseline_px=oy/EMU_PER_PX+oh/EMU_PER_PX-3.5
arrow_pic=make_picture(slide_no,f,arrow_x,round(baseline_px*EMU_PER_PX-f['baselineFromTopPt']*EMU_PER_PT))
idx=trees[slide_no].index(old);trees[slide_no].insert(idx+1,arrow_pic);trees[slide_no].insert(idx+2,suffix_shape)

# Place empty-set SVG labels over their table cells while retaining editable tables.
table_positions={}
for f in table_formulas:
 s=f['slide'];modified_slides.add(s);frames=slides[s].xpath('.//p:graphicFrame[a:graphic/a:graphicData/a:tbl]',namespaces=NS)
 choices=[fr for fr in frames if fr.getparent() is not None and fr.getparent().tag==q('mc','Choice')]
 if len(choices)!=1:raise ValueError(f'slide {s}: expected one table Choice, got {len(choices)}')
 frame=choices[0];tbl=frame.find('.//a:tbl',NS);rows=tbl.findall('a:tr',NS)
 row=rows[f['row']];cells=row.findall('a:tc',NS);cell=cells[f['col']]
 text=''.join(cell.xpath('.//a:t/text()',namespaces=NS))
 if text not in {'','∅'}:raise ValueError(f'{f["name"]}: expected empty-set table cell, got {text!r}')
 for alt_frame in frames:
  alt_rows=alt_frame.xpath('.//a:tbl/a:tr',namespaces=NS)
  for t in alt_rows[f['row']].findall('a:tc',NS)[f['col']].xpath('.//a:t',namespaces=NS):t.text=''
 xfrm=frame.find('p:xfrm',NS);off=xfrm.find('a:off',NS);ext=xfrm.find('a:ext',NS)
 table_x,table_y=int(off.get('x')),int(off.get('y'))
 col_widths=[int(c.get('w')) for c in tbl.findall('a:tblGrid/a:gridCol',NS)]
 row_heights=[int(r.get('h')) for r in rows]
 cell_x=table_x+sum(col_widths[:f['col']]);cell_y=table_y+sum(row_heights[:f['row']])
 width=round(f['widthPt']*EMU_PER_PT);height=round(f['heightPt']*EMU_PER_PT)
 x=cell_x+(col_widths[f['col']]-width)//2;y=cell_y+(row_heights[f['row']]-height)//2
 pic=make_picture(s,f,x,y);wrapper=frame.getparent().getparent();idx=trees[s].index(wrapper);trees[s].insert(idx+1,pic)
 table_positions[f['name']]={'row':f['row'],'col':f['col'],'cell_text_before':text,'cell_text_after':'','math_overlay':f['latex'],'x':x,'y':y,'cx':width,'cy':height}

# Keep code identifiers in Consolas and pseudocode at 14pt.
def set_run_font(run,font='Consolas',size=1200):
 rp=run.find('a:rPr',NS)
 if rp is None:rp=etree.Element(q('a','rPr'));run.insert(0,rp)
 rp.set('sz',str(size))
 for tag in ('latin','ea','cs'):
  item=rp.find(f'a:{tag}',NS)
  if item is None:item=etree.SubElement(rp,q('a',tag))
  item.set('typeface',font)

for s in range(1,16):
 for sh in slides[s].xpath('.//p:sp[.//a:t]',namespaces=NS):
  name=sh.find('.//p:cNvPr',NS).get('name','')
  size=1400 if name=='s12_body_pseudocode' else 1200
  if re.search(r'__code_\d+$',name) or name=='s12_body_pseudocode':
   modified_slides.add(s)
   for run in sh.xpath('.//a:r',namespaces=NS):set_run_font(run,'Consolas',size)
  if name in {'s08_body_prompt','s12_body_implementation','s12_body_source'}:
   for run in sh.xpath('.//a:r',namespaces=NS):
    text=''.join(run.xpath('./a:t/text()',namespaces=NS))
    rp=run.find('a:rPr',NS);fonts=[] if rp is None else [rp.find(f'a:{tag}',NS).get('typeface') for tag in ('latin','ea','cs') if rp.find(f'a:{tag}',NS) is not None]
    if (text=='ANCESTORS' or text in {'FamilyGraph','FamilyTreeBuilder','persons','edges'}) and ('Consolas' in fonts or text=='ANCESTORS'):
     modified_slides.add(s)
     set_run_font(run,'Consolas',1200)

for s in (13,14):
 frames=slides[s].xpath('.//p:graphicFrame[a:graphic/a:graphicData/a:tbl]',namespaces=NS)
 modified_slides.add(s)
 for frame in frames:
  for cell in frame.xpath('.//a:tc',namespaces=NS):
   text=''.join(cell.xpath('.//a:t/text()',namespaces=NS))
   if text in {'children','parents'}:
    for run in cell.xpath('.//a:r',namespaces=NS):set_run_font(run,'Consolas',1200)

# Ensure one declared SVG content type; carry forward existing slide 15 assets.
ct=etree.fromstring(entries['[Content_Types].xml'],parser)
if not any(e.tag==q('ct','Default') and e.get('Extension','').lower()=='svg' for e in ct):
 content_types_modified=True
 e=etree.SubElement(ct,q('ct','Default'));e.set('Extension','svg');e.set('ContentType','image/svg+xml')
if content_types_modified:entries['[Content_Types].xml']=etree.tostring(ct,xml_declaration=True,encoding='UTF-8',standalone=True)
for s in modified_slides:
 entries[f'ppt/slides/slide{s}.xml']=etree.tostring(slides[s],xml_declaration=True,encoding='UTF-8',standalone=True)
for s in relationship_modified:
 entries[f'ppt/slides/_rels/slide{s}.xml.rels']=etree.tostring(rels[s],xml_declaration=True,encoding='UTF-8',standalone=True)

with ZipFile(out,'w',ZIP_DEFLATED) as z:
 for name,data in entries.items():z.writestr(name,data)

# Merge the already-rendered slide 15 math assets and source metadata into this release.
pilot=root/'math-svg-slide15-pilot';oldmeta=json.loads((pilot/'math-assets/metadata.json').read_text(encoding='utf-8'))
old_formulas=oldmeta['formulas']
for f in old_formulas:
 src_svg=pilot/f['svgPath'];dst_svg=out_root/'math-assets'/src_svg.name
 shutil.copy2(src_svg,dst_svg)
 png_src=pilot/f['fallbackPngPath']
 shutil.copy2(png_src,out_root/'.build'/Path(png_src).name)
 f['slide']=15;f['source']='Slide 15 source shape text';f['class']='MATH'
all_math=old_formulas+formulas
for f in all_math:f['class']='MATH'
manifest['math']=all_math
manifest['sourcePptx']=str(base)
manifest['sourceSha256']=hashlib.sha256(base.read_bytes()).hexdigest()
manifest['outputPptx']=str(out)
manifest['outputSha256']=hashlib.sha256(out.read_bytes()).hexdigest()
manifest['tableCells']=table_positions
(out_root/'math-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
meta={'schema':'familygraph.full-deck-math-svg.v1','renderer':'MathJax 4.1.3','sourceOfTruth':'LaTeX','sourcePptx':str(base),'outputPptx':out.name,'formulas':all_math}
(out_root/'math-assets/metadata.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

print(json.dumps({'source':str(base),'output':str(out),'new_math_assets':len(formulas),'existing_slide15_assets':len(old_formulas),'table_math_cells':table_positions,'output_sha256':hashlib.sha256(out.read_bytes()).hexdigest()},ensure_ascii=True,indent=2))

