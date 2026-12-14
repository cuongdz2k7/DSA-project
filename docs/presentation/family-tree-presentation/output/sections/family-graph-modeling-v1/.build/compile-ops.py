from pathlib import Path
import json,sys,zipfile,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent.parent;stage=root/'.build'/sys.argv[1];project=root.parents[2]
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
for k,v in ns.items():ET.register_namespace(k,v)
frames=load(root/'slide-list.json')['frames']
ops=[{'op':'set_core_properties','title':'Family Graph Modeling','author':'Family Graph Project','subject':'Records to directed graph: complete N1–N9 section'}]
with zipfile.ZipFile(stage/'authored.pptx') as z:
 for i,f in enumerate(frames):
  ops.extend([{'op':'add_slide','layout_index':4},{'op':'set_semantic_text','slide_index':i,'role':'title','text':' '}])
  tree=ET.fromstring(z.read(f'ppt/slides/slide{i+1}.xml')).find('p:cSld/p:spTree',ns)
  shapes=[el for el in tree if el.tag.split('}')[-1] in ('sp','cxnSp','graphicFrame','grpSp')]
  mapping={el.find('.//p:cNvPr',ns).get('id'):str(j+3) for j,el in enumerate(shapes)}
  for el in shapes:
   for ref in el.findall('.//a:stCxn',ns)+el.findall('.//a:endCxn',ns):ref.set('id',mapping[ref.get('id')])
   for parent in el.iter():
    for c in list(parent):
     if c.tag==f'{{{ns["p"]}}}ph':parent.remove(c)
   ops.append({'op':'add_raw_shape_xml','slide_index':i,'shape_xml':ET.tostring(el,encoding='unicode')})
  ops.append({'op':'add_notes','slide_index':i,'text':f['speech']+'\nSources: approved Section Plan + Visual Storyboard (.build/sources); docs/contracts/model-contract.md; src/main/java/com/familygraph/model/graph/FamilyGraph.java; src/main/java/com/familygraph/familytree/FamilyTreeBuilder.java. Graph definitions/space reference: https://algs4.cs.princeton.edu/42digraph/ and https://algs4.cs.princeton.edu/code/javadoc/edu/princeton/cs/algs4/Digraph.html. Synthetic fixture; illustrative results, not Java execution. No legal/medical inference. Node ID14/Gender12 approved. Scope '+f['step']+'.'})
plan={'deck_title':'Family Graph Modeling','brief':'Complete approved records→need→graph→query applications→DAG/tree→adjacency/index/storage narrative, N1–N9 only.','audience':'Đã học graph cơ bản','objective':'Explain records-to-directed-graph modeling accurately through stable editable visuals and staged evidence.','assumptions':['Approved six-person/five-edge fixture and genders unchanged.','ID Roboto Bold14pt/Gender Roboto Regular12pt retained.','Static states for progressive disclosure; not execution traces.','No cover, disclaimer, unrelated closing or other sections; generic skill defaults defer to approved section scope.'],'slides':[{'slide_number':f['slide'],'story_role':'opening' if f['slide']==1 else 'explanation','archetype_id':'table' if f['tables'] else 'content_text','action_title':f['title'],'key_points':[f['goal']],'visual_hint':'Native tables/labels plus attached two-line circle graph as appropriate; stable geometry; no rasterized evidence.','source_note':'Approved synthetic fixture; contract illustration, not executed result.'} for f in frames]}
(root/'slides.json').write_text(json.dumps({'plan':plan,'ops':{'operations':ops}},ensure_ascii=False,indent=2),encoding='utf-8')
m=load(project/'contracts/resolved_manifest.json');summary={}
for aid in ['table','two_column','content_bullets','process_flow','executive_summary']:
 summary[aid]=[{'name':r['layout_name'],'index':r['layout_index'],'split':r.get('capabilities',{}).get('is_split_panel',False),'editable_regions':r.get('editable_regions',[])} for r in m['archetypes'][aid].get('resolved_layouts',[])[:2]]
(stage/'contract-comprehension.json').write_text(json.dumps({'archetypes':summary,'chosenLayout':'TITLE_ONLY index4, allowed manual/table content layout; reuse native title and full manual region, not tiny body placeholder union','primaryColor':'000000','canvasInches':[10,5.625],'layoutVariation':'Stable source layout across sequential states; different table/graph/full-width compositions by cognitive task. No decorative alternate panels introduced.'},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'ok':True,'slides':len(frames),'operations':len(ops)}))
