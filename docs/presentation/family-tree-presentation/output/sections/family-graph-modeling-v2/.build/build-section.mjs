import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {createRequire} from 'node:module';
import {FileBlob,PresentationFile} from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const project=path.resolve(root,'../../..');
const revision=process.argv[2]??'r1';
const stage=path.join(root,'.build',revision);
await fs.mkdir(stage,{recursive:true});
const SKILL='C:/Users/Cuong/.codex/plugins/cache/openai-primary-runtime/presentations/26.1020.11127/skills/presentations';
const RUNTIME='C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
process.env.RUNTIME_NODE_MODULES=RUNTIME;
const require=createRequire(path.join(RUNTIME,'@oai/artifact-tool/package.json'));
const {Canvas,FontLibrary}=require('skia-canvas');
const p=await PresentationFile.importPptx(await FileBlob.load(path.join(project,'contracts/base_template.pptx')));
for(const f of ['Prata','Roboto'])if(!FontLibrary.families.includes(f))throw Error('Missing font '+f);
const ctx=new Canvas(20,20).getContext('2d');
const px=n=>n*96,pt=n=>n*96/72;
const palette={white:'FFFFFF',text:'000000',muted:'A1A8C0',surface:'E1E5EE',stroke:'5F6980',active:'BFD3FF',activeStroke:'4F7EDC'};
const people=[{id:'A',gender:'MALE'},{id:'B',gender:'FEMALE'},{id:'C',gender:'MALE'},{id:'D',gender:'FEMALE'},{id:'E',gender:'UNKNOWN'},{id:'F',gender:'UNKNOWN'}];
const edges=[['A','C'],['B','C'],['A','D'],['B','D'],['C','E']];
const fixture={kind:'synthetic, approved section fixture; not Java execution',persons:people,edges,genderApproval:'User selected A/C MALE; B/D FEMALE; E/F UNKNOWN in this turn',sources:{sectionPlan:'C:/Users/Cuong/.codex/plans/01a15f3d-0b30-7c62-b217-b0d6fca39e32/01a1600d-1199-7cb2-9c3a-de0994213a57/PLAN.md',storyboard:'C:/Users/Cuong/.codex/plans/01a15f3d-0b30-7c62-b217-b0d6fca39e32/01a16015-a1bb-7313-bd20-4a3e9ad3ca3e/PLAN.md'}};
const nodeSpec={circle:true,font:'Roboto',lines:[{role:'Person ID',fontPt:14,bold:true},{role:'Gender',fontPt:12,bold:false}],displayMapping:{UNKNOWN:'UNK',MALE:'MALE',FEMALE:'FEMALE'},colorMeaning:'semantic state only, never gender',paddingPx:8,safetyPx:4,scope:'graph_model nodes across N1–N9 full Family Graph Modeling section',approval:'User approved ID14/Gender12 for prototype and explicitly requested retaining the new node structure for full section',reason:'two-line hierarchy while keeping the smaller line at the approved 12 pt floor',sourceGenderUnchanged:true};
const notesBase='Family Graph Modeling v2. Approved G1–G4, C09/C10. Synthetic fixture and contract illustrations, not Java execution. Business purpose: marriage consanguinity check using common ancestors within three generations as defined by project. No general legal or medical conclusion. Native editable evidence. No query algorithm details.';
const specs=JSON.parse(await fs.readFile(path.join(root,'specs.json'),'utf8'));
let currentSpec;
const frames=[];const measurements=[];
function measure(value,font='Roboto',size=12,bold=false){ctx.font=`${bold?'bold ':''}${pt(size)}px "${font}"`;const m=ctx.measureText(value);return {width:m.width,height:Math.max(m.actualBoundingBoxAscent+m.actualBoundingBoxDescent,pt(size)),ascent:m.actualBoundingBoxAscent,descent:m.actualBoundingBoxDescent};}
function txt(s,key,value,x,y,w,h,{font='Roboto',size=12,bold=false,align='left',fill='000000'}={}){
 const a=s.shapes.add({geometry:'textbox',name:`s${String(frames.length).padStart(2,'0')}_${key}`,position:{left:px(x),top:px(y),width:px(w),height:px(h)},fill:'none',line:{fill:'none',width:0}});
 a.text=value;a.text.style={typeface:font,fontSize:pt(size),bold,color:'#'+fill,alignment:align,verticalAlignment:'middle',insets:0,autoFit:'none',wrap:'none'};
 return a;
}
function rule(s,key,x,y,w,color='E1E5EE'){
 const a=s.shapes.add({geometry:'connector',kind:'straight',name:`s${frames.length}_rule_${key}`,position:{left:px(x),top:px(y),width:px(w),height:0},line:{style:'solid',fill:'#'+color,width:pt(.5)}});return a;
}
function slide(step,state,title,subtitle,speech,goal){
 const s=p.slides.add({width:960,height:540});s.setLayout(p.layouts.getById('/ppt/slideLayouts/slideLayout5.xml'));
 frames.push({slide:frames.length+1,step,state,title,subtitle,goal,speech,nodes:[],edges:[],tables:[]});
 const t=s.placeholders.getItem('title');t.name=`s${String(frames.length).padStart(2,'0')}_title`;t.text=title;
 t.position={left:px(.7874),top:px(.4867),width:px(8.4252),height:px(.6263)};
 t.text.style={typeface:'Prata',fontSize:pt(30),color:'#000000',bold:false,autoFit:'none',wrap:'none',insets:{left:px(.09998),right:px(.09998),top:0,bottom:0}};
 txt(s,'body_prompt',subtitle,.89,1.31,8.25,.31);
 txt(s,'body_source',currentSpec.source_line,.89,5.10,5.30,.26);
 txt(s,'body_page',String(frames.length).padStart(2,'0'),8.70,5.10,.43,.26,{align:'right'});
 s.speakerNotes.textFrame.setText(`${notesBase}\nNarrative ${step}; state ${state}.\nMục tiêu: ${goal}\nLời giải thích: ${speech}`);
 return s;
}
function table(s,key,values,x,y,w,rowH,colW,active=[]){
 const t=s.tables.add({rows:values.length,columns:values[0].length,left:px(x),top:px(y),width:px(w),height:px(rowH*values.length),columnWidths:colW.map(px),values});
 t.name=`table_${key}`;t.styleOptions={headerRow:false,bandedRows:false,bandedColumns:false};t.borders.assign({style:'solid',fill:'none',width:0});
 t.cells.block({row:0,column:0,rowCount:values.length,columnCount:values[0].length}).assign({margins:{left:7,right:7,top:4,bottom:4}});
 for(let r=0;r<values.length;r++){
  t.rows[r].height=px(rowH);
  for(let c=0;c<values[0].length;c++){
   const cell=t.getCell(r,c);cell.fill='#'+(r===0?palette.surface:active.includes(r)?palette.active:palette.white);
   cell.text.style={typeface:'Roboto',fontSize:pt(12),bold:r===0,color:'#000000',alignment:c===0?'left':'center',verticalAlignment:'middle',autoFit:'none',wrap:'none'};
  }
  rule(s,key+'_'+r,x,y+(r+1)*rowH,w,r===0?palette.muted:palette.surface);
 }
 frames.at(-1).tables.push({key,values,x,y,w,rowH,colW,activeRows:active});return t;
}
const personRows=[['ID','Gender'],...people.map(a=>[a.id,a.gender==='UNKNOWN'?'UNK':a.gender])];
const edgeRows=[['Cha/mẹ','Con'],...edges];
function records(s,{persons=[],relations=[]}={}){
 txt(s,'body_people_head','Người',.89,1.74,2.35,.33,{font:'Prata',size:20});
 txt(s,'body_edge_head','Quan hệ',3.57,1.74,1.95,.33,{font:'Prata',size:20});
 table(s,'persons',personRows,.89,2.16,2.30,.35,[.70,1.60],persons);
 table(s,'relations',edgeRows,3.57,2.16,1.95,.35,[1.15,.80],relations);
}
function aside(s,head,lines){
 txt(s,'body_aside_head',head,6.04,1.90,3.0,.36,{font:'Prata',size:20});
 lines.forEach((v,i)=>txt(s,`body_aside_${i}`,v,6.04,2.48+i*.39,3.08,.31));
}
const positions={A:[5.02,2.25],B:[7.32,2.25],C:[5.02,3.50],D:[7.32,3.50],E:[4.65,4.65],F:[8.56,4.65]};
function graph(s,edgeSubset=[],active=[],{states={},edgeStates={}}={}){
 const objects={};
 for(const a of people){
  const gender=a.gender==='UNKNOWN'?'UNK':a.gender;
  const idM=measure(a.id,'Roboto',14,true),gM=measure(gender,'Roboto',12,false);
  const blockW=Math.max(idM.width,gM.width),blockH=pt(14)*1.1+pt(12)*1.1;
  const paddedW=blockW+16,paddedH=blockH+16;
  const d=Math.hypot(paddedW,paddedH)+4;const [x,y]=positions[a.id];
  const state=states[a.id]??(active.includes(a.id)?'active':'neutral');
  const paint={neutral:['FFFFFF','5F6980'],active:['BFD3FF','4F7EDC'],result:['C7DFC4','6FA36A'],error:['F4C1BF','D46A63']}[state];
  const aShape=s.shapes.add({geometry:'ellipse',name:`graph_model_node_${a.id}_state_${state}`,position:{left:px(x)-d/2,top:px(y)-d/2,width:d,height:d},fill:'#'+paint[0],line:{style:'solid',fill:'#'+paint[1],width:pt(1)}});
  aShape.text.style={typeface:'Roboto',fontSize:pt(12),color:'#000000',alignment:'center',verticalAlignment:'middle',insets:0,autoFit:'none',wrap:'none',lineSpacing:1.1};
  aShape.text.set([{spaceBefore:0,spaceAfter:0,runs:[{run:a.id,style:{typeface:'Roboto',fontSize:'14pt',bold:true,color:'#000000'}}]},{spaceBefore:0,spaceAfter:0,runs:[{run:gender,style:{typeface:'Roboto',fontSize:'12pt',bold:false,color:'#000000'}}]}]);
  const rec={id:a.id,gender:a.gender,displayGender:gender,shapeId:aShape.id,center:{x:px(x),y:px(y)},diameter:d,idMeasure:idM,genderMeasure:gM,blockW,blockH,paddedW,paddedH,state};
  frames.at(-1).nodes.push(rec);measurements.push({slide:frames.length,...rec});objects[a.id]=aShape;
 }
 for(const [from,to] of edgeSubset){
  const edgeState=edgeStates[from+'_'+to]??(edgeSubset.length===1?'active':'neutral');
  const edgeColor={neutral:'5F6980',active:'4F7EDC',result:'6FA36A',error:'D46A63'}[edgeState];
  const anchors=from==='E'&&to==='A'?{fromSide:'left',toSide:'left'}:from==='A'&&to==='D'?{fromIdx:5,toIdx:1}:from==='B'&&to==='C'?{fromIdx:3,toIdx:7}:{fromSide:'bottom',toSide:'top'};
  const a=s.shapes.connect(objects[from],objects[to],{kind:'straight',...anchors,line:{style:'solid',fill:'#'+edgeColor,width:pt(1)},tail:{type:'triangle',width:'sm',length:'sm'}});
  a.name=`graph_model_edge_${from}_to_${to}`;
  frames.at(-1).edges.push({from,to,name:a.name,shapeId:a.id,state:edgeState,route:from==='A'&&to==='D'?'straight ellipse sites5→1':from==='B'&&to==='C'?'straight ellipse sites3→7':'straight bottom-to-top'});
 }
 txt(s,'body_gender_key','UNK = UNKNOWN',6.65,5.10,1.80,.25);
}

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
