from pathlib import Path
import json
root=Path(__file__).resolve().parent.parent
old=root.parent/'family-graph-modeling-v1'/'.build'
src=(old/'build-section.mjs').read_text(encoding='utf-8')
src=src.split('// N1: records first')[0]
src=src.replace("txt(s,'body_fixture','Source: Ví dụ giả định · A–F',.89,5.04,3.20,.26);", "txt(s,'body_source',currentSpec.source_line,.89,5.10,5.30,.26);")
src=src.replace("8.70,5.04,.43,.26", "8.70,5.10,.43,.26")
src=src.replace("6.65,5.04,1.80,.25", "6.65,5.10,1.80,.25")
src=src.replace("const notesBase=", "const notesBase=")
start=src.index('const notesBase=');end=src.index('const frames=',start)
src=src[:start]+'''const notesBase='Family Graph Modeling v2. Approved G1–G4, C09/C10. Synthetic fixture and contract illustrations, not Java execution. Business purpose: marriage consanguinity check using common ancestors within three generations as defined by project. No general legal or medical conclusion. Native editable evidence. No query algorithm details.';
const specs=JSON.parse(await fs.readFile(path.join(root,'specs.json'),'utf8'));
let currentSpec;
'''+src[end:]
src+='''
for(const spec of specs.slides){
 currentSpec=spec;
 const s=slide(spec.step,spec.state,spec.title,spec.subtitle,spec.speech,spec.goal);
 Object.assign(frames.at(-1),{slide_id:spec.slide_id,slide_type:spec.slide_type,logic:spec.logic,knowledge_ids:spec.knowledge_ids,method:spec.method,source_line:spec.source_line});
 for(const b of spec.blocks){
  if(b.kind==='text')txt(s,'body_'+b.key,b.text,b.x,b.y,b.w,b.h,{font:b.font,size:b.size,bold:b.bold});
  else if(b.kind==='rule')rule(s,b.key,b.x,b.y,b.w);
  else if(b.kind==='table')table(s,b.key,b.values,b.x,b.y,b.w,b.rowH,b.colW,b.activeRows);
  else if(b.kind==='graph')graph(s,b.edges,[],{states:b.states,edgeStates:b.edgeStates});
  else throw Error('Unknown block '+b.kind);
 }
}
await fs.writeFile(path.join(root,'slide-list.json'),JSON.stringify({sectionComplete:true,architecture:'content/sections/family-graph-modeling/SLIDE_ARCHITECTURE.json',animation:'none; distinct cognitive tasks, not reveal frames',frames},null,2));
await fs.writeFile(path.join(stage,'measurement-evidence.json'),JSON.stringify({method:'Actual font measurements using skia-canvas; not PowerPoint',fonts:FontLibrary.families.filter(x=>/Prata|Roboto/.test(x)),nodes:measurements,frames},null,2));
await (await PresentationFile.exportPptx(p)).save(path.join(stage,'authored.pptx'));
console.log(JSON.stringify({ok:true,revision,slides:frames.length,stage}));
'''
(root/'.build/build-section.mjs').write_text(src,encoding='utf-8')
src=(old/'compile-ops.py').read_text(encoding='utf-8')
src=src.replace('Records to directed graph: complete N1–N9 section','Family Graph Modeling: concepts, reasoning, editable evidence')
src=src.replace('Complete approved records→need→graph→query applications→DAG/tree→adjacency/index/storage narrative, N1–N9 only.','Approved Motivation→Problem→Input/Output→Graph→project query applications→DAG/tree→storage/index/space. CONTENT, HYBRID and VISUALIZATION follow G4.')
src=src.replace('Explain records-to-directed-graph modeling accurately through stable editable visuals and staged evidence.','Explain the modeling problem and reasoning visibly, including marriage consanguinity check under the project criterion, using stable editable evidence.')
src=src.replace('Static states for progressive disclosure; not execution traces.','Physical slides follow G4 cognitive tasks, not storyboard states; no Java runtime claim.')
src=src.replace("'No legal/medical inference.","'No legal/medical inference.")
src=src.replace('Synthetic fixture; illustrative results, not Java execution. No legal/medical inference.', 'Synthetic fixture; illustrative results, not Java execution. Business query: marriage consanguinity check under project three-generation criterion; evidence is common ancestors and paths. Not a general legal/medical conclusion.')
src=src.replace("'source_note':'Approved synthetic fixture; contract illustration, not executed result.'", "'source_note':'Approved G1–G4; project marriage-check criterion; synthetic fixture/contract illustration, not executed result.'")
(root/'.build/compile-ops.py').write_text(src,encoding='utf-8')
for name in ['finalize-render.mjs','validate-text.mjs']:
 (root/'.build'/name).write_bytes((old/name).read_bytes())

# Geometry corrections only; no content/fixture changes. Keep canonical Specs aligned.
for target in [root/'specs.json',root.parents[2]/'content/sections/family-graph-modeling/SLIDE_SPECS.json']:
 d=json.loads(target.read_text(encoding='utf-8'))
 for s in d['slides']:
  for b in s['blocks']:
   if s['slide_id']=='FGM-PROB' and b['key']=='marriage_head':
    b.update(text='Kiểm tra hôn nhân\ncận huyết',h=.68,y=1.78)
   if s['slide_id']=='FGM-MAP' and b['kind']=='table':b.update(rowH=.35,y=2.52)
   if s['slide_id']=='FGM-MAP' and b['key']=='mapping':b.update(y=4.76,h=.25)
   if s['slide_id']=='FGM-DAG' and b['key']=='conclusion':b.update(y=4.64,h=.43)
   if s['slide_id']=='FGM-PARENTS' and b['kind']=='table':b['rowH']=.35
   if s['slide_id']=='FGM-PARENTS' and b['key']=='rule':b.update(y=4.66,h=.40)
   if s['slide_id']=='FGM-SPACE' and b['key']=='fixture':b.update(y=4.78,h=.25)
 target.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
print('Prepared v2 builder and geometry; no PPTX authored')
