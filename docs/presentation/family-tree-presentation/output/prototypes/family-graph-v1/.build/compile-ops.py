from pathlib import Path
import json,sys,zipfile,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent.parent
rev=sys.argv[1] if len(sys.argv)>1 else 'r1'
stage=root/'.build'/rev
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
for k,v in ns.items():ET.register_namespace(k,v)
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
frames=load(root/'slide-list.json')['frames']
def routed_outer_edge(el,tree):
 """Native connector with attached endpoints and an explicit non-crossing outer route."""
 name=el.find('.//p:cNvPr',ns)
 if name is None or name.get('name')!='graph_model_edge_A_to_D':return
 node_map={s.find('.//p:cNvPr',ns).get('name'):s for s in tree if s.find('.//p:cNvPr',ns) is not None}
 def box(nid):
  s=next(s for k,s in node_map.items() if k.startswith(f'graph_model_node_{nid}_'))
  x=s.find('./p:spPr/a:xfrm',ns);o=x.find('a:off',ns);e=x.find('a:ext',ns)
  return tuple(int(v) for v in [o.get('x'),o.get('y'),e.get('cx'),e.get('cy')])
 ax,ay,aw,ah=box('A');dx,dy,dw,dh=box('D')
 start=(ax+aw//2,ay);end=(dx+dw,dy+dh//2)
 rail=int(1.68*914400);outer=int(8.10*914400)
 points=[start,(start[0],rail),(outer,rail),(outer,end[1]),end]
 left=min(x for x,y in points);top=min(y for x,y in points);w=max(x for x,y in points)-left;h=max(y for x,y in points)-top
 sp=el.find('p:spPr',ns);xf=sp.find('a:xfrm',ns);xf.attrib.clear()
 xf.find('a:off',ns).attrib.update(x=str(left),y=str(top));xf.find('a:ext',ns).attrib.update(cx=str(w),cy=str(h))
 for g in list(sp):
  if g.tag.split('}')[-1] in ('prstGeom','custGeom'):sp.remove(g)
 geom=ET.Element(f'{{{ns["a"]}}}custGeom')
 for tag in ['avLst','gdLst','ahLst','cxnLst']:ET.SubElement(geom,f'{{{ns["a"]}}}{tag}')
 ET.SubElement(geom,f'{{{ns["a"]}}}rect',{'l':'0','t':'0','r':'r','b':'b'})
 paths=ET.SubElement(geom,f'{{{ns["a"]}}}pathLst');route=ET.SubElement(paths,f'{{{ns["a"]}}}path',{'w':str(w),'h':str(h),'fill':'none','stroke':'1','extrusionOk':'0'})
 for j,(x,y) in enumerate(points):
  cmd=ET.SubElement(route,f'{{{ns["a"]}}}'+('moveTo' if j==0 else 'lnTo'))
  ET.SubElement(cmd,f'{{{ns["a"]}}}pt',{'x':str(x-left),'y':str(y-top)})
 sp.insert(1,geom)
 el.find('.//a:stCxn',ns).set('idx','0');el.find('.//a:endCxn',ns).set('idx','6')
ops=[{'op':'set_core_properties','title':'Family Graph Modeling — N1–N3 Prototype','author':'Family Graph Project','subject':'Editable records-to-directed-graph prototype'}]
with zipfile.ZipFile(stage/'authored.pptx') as z:
 for i,frame in enumerate(frames):
  ops.extend([{'op':'add_slide','layout_index':4},{'op':'set_semantic_text','slide_index':i,'role':'title','text':' '}])
  tree=ET.fromstring(z.read(f'ppt/slides/slide{i+1}.xml')).find('p:cSld/p:spTree',ns)
  shapes=[el for el in tree if el.tag.split('}')[-1] in ('sp','cxnSp','graphicFrame','grpSp')]
  mapping={el.find('.//p:cNvPr',ns).get('id'):str(j+3) for j,el in enumerate(shapes)}
  for el in shapes:
   # Use standard native straight connectors. A custom outer connector from r2
   # was not drawn by the render engine; retained r2 is diagnostic history only.
   # Agent Slides allocates sequential IDs on append; pre-map references in every connector.
   for ref in el.findall('.//a:stCxn',ns)+el.findall('.//a:endCxn',ns):ref.set('id',mapping[ref.get('id')])
   for parent in el.iter():
    for child in list(parent):
     if child.tag==f'{{{ns["p"]}}}ph':parent.remove(child)
   ops.append({'op':'add_raw_shape_xml','slide_index':i,'shape_xml':ET.tostring(el,encoding='unicode')})
  ops.append({'op':'add_notes','slide_index':i,'text':frame['speech']+'\nSynthetic approved fixture; not Java execution. Scope '+frame['step']+'. Gender source UNKNOWN displays as UNK. Template master1 / TITLE_ONLY. Sources: fixture.json; approved user request; content/GLOBAL_NARRATIVE_STRATEGY.md.'})
plan={'deck_title':'Family Graph Modeling — N1–N3 Prototype','brief':'Prototype: records → indirect retrieval need → directed graph; no N4–N9, no cover or closing.','audience':'Đã học graph cơ bản','objective':'Validate editable native graphs, approved two-line node typography, template consistency and narrative continuity.','assumptions':['User approved genders A/C MALE; B/D FEMALE; E/F UNKNOWN.','User approved node ID14 bold and Gender12 regular for this prototype.','Static frames implement progressive disclosure, without animation.','One narrative step may span several frames.'],'slides':[{'slide_number':f['slide'],'story_role':'opening' if f['slide']==1 else 'explanation','archetype_id':'table' if f['step']!='N3' else 'content_text','action_title':f['title'],'key_points':[f['goal']],'visual_hint':'Native tables with stable geometry' if f['step']!='N3' else 'Native two-line circles and attached directed connectors','source_note':'Approved synthetic fixture; not executed output.'} for f in frames]}
doc={'plan':plan,'ops':{'operations':ops}}
(root/'slides.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2),encoding='utf-8')
# Record comprehension from the complete manifest rather than a guessed layout.
project=root.parents[2]
manifest=load(project/'contracts/resolved_manifest.json')
selected={}
for aid in ['table','two_column','content_bullets','process_flow','executive_summary']:
 a=manifest['archetypes'][aid]
 selected[aid]=[{'name':r['layout_name'],'index':r['layout_index'],'split':r.get('capabilities',{}).get('is_split_panel',False),'editable_regions':r.get('editable_regions',[])} for r in a.get('resolved_layouts',[])[:2]]
(stage/'contract-comprehension.json').write_text(json.dumps({'firstFiveArchetypes':selected,'chosenLayout':{'name':'TITLE_ONLY','index':4,'reason':'Allowed native/manual content layout; preferred TITLE_AND_BODY has a very short body placeholder. Reuse template title and its manual region rather than treating placeholder union as safe content area.'},'primaryColor':'000000','profileUnchanged':True,'splitPanelUsed':False,'templateSizeInches':[10,5.625]},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'ok':True,'slides':len(frames),'operations':len(ops),'output':str(root/'slides.json')}))
