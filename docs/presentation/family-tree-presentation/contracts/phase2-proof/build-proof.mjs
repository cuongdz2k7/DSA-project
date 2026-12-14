import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {createRequire} from 'node:module';
import {FileBlob,PresentationFile} from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const ART='C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool';
process.env.RUNTIME_NODE_MODULES='C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const SKILL='C:/Users/Cuong/.codex/plugins/cache/openai-primary-runtime/presentations/26.1020.11127/skills/presentations';
const PY='C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe';
Error.stackTraceLimit=30;
process.on('uncaughtException',e=>{console.error(e.stack);process.exit(1);});
const require=createRequire(path.join(ART,'package.json'));
const {Canvas,FontLibrary}=require('skia-canvas');
const {applyPresentationChartFont,finalizePresentation}=await import(pathToFileURL(path.join(SKILL,'container_tools/artifact_tool_utils.mjs')).href);
const root=path.dirname(fileURLToPath(import.meta.url));
const revision=process.argv[2]??'v1';
const build=path.join(root,'.build',revision),out=path.join(root,'output');
await fs.mkdir(build,{recursive:true});await fs.mkdir(out,{recursive:true});
const p=await PresentationFile.importPptx(await FileBlob.load(path.join(root,'../base_template.pptx')));
const policy=JSON.parse(await fs.readFile(path.join(root,'design-system-policy.json'),'utf8'));
for(const f of ['Prata','Roboto','Consolas'])if(!FontLibrary.families.includes(f))throw new Error(`Required font unavailable: ${f}`);
const ctx=new Canvas(10,10).getContext('2d');
const inPx=x=>x*96,pt=x=>x*96/72;
const color=x=>'#'+x;
const C=policy.base;
const measurements=[],meta=[],fixture={purpose:'Synthetic design-system fixture, not repository execution or benchmark',family:{nodes:[],edges:[]},trace:{nodes:[],edges:[],frames:[]},comparison:{categories:['A','B','C'],values:[8,5,7],unit:'lượt xử lý giả lập'}};
function measure(text,font='Roboto',size=12,bold=false){ctx.font=`${bold?'bold ':''}${pt(size)}px "${font}"`;const m=ctx.measureText(text);return {width:m.width,height:Math.max(m.actualBoundingBoxAscent+m.actualBoundingBoxDescent,pt(size)),ascent:m.actualBoundingBoxAscent,descent:m.actualBoundingBoxDescent};}
function text(slide,name,value,x,y,w,h,{font='Roboto',size=12,bold=false,align='left',fill=C.text}={}){
 const a=slide.shapes.add({geometry:'textbox',name,position:{left:inPx(x),top:inPx(y),width:inPx(w),height:inPx(h)},fill:'none',line:{style:'solid',fill:'none',width:0}});
 a.text=value;a.text.style={typeface:font,fontSize:pt(size),bold,color:color(fill),alignment:align,verticalAlignment:'middle',insets:0,autoFit:'none',wrap:'none'};
 return a;
}
function newSlide(title,n){
 console.log('Authoring proof slide',n);
 const s=p.slides.add({width:960,height:540});s.setLayout(p.layouts.getById('/ppt/slideLayouts/slideLayout5.xml'));
 const t=s.placeholders.getItem('title');t.name=`s${String(n).padStart(2,'0')}_title`;t.text=title;
 t.position={left:inPx(.7874),top:inPx(.4867),width:inPx(8.4252),height:inPx(.6263)};
 t.text.style={typeface:'Prata',fontSize:pt(30),color:'#000000',bold:false,autoFit:'none',wrap:'none',insets:{left:inPx(.09998),right:inPx(.09998),top:0,bottom:0}};
 s.speakerNotes.textFrame.setText('Phase 2 design proof. Synthetic fixture only. Source design: templates/template.pptx, master1/layout TITLE_ONLY; contracts/phase2-handoff.md. User approved semantic palette, circular native nodes and font roles. No project algorithm results are claimed.');
 meta.push({slide:n,title,nodes:[],edges:[],tables:[]});return s;
}
function node(s,graph,data,state,cx,cy,{budget=.90}={}){
 let label=data.label,m=measure(label),D=Math.hypot(m.width+16,m.height+16)+2;
 if(D>inPx(budget)){label=data.id;m=measure(label);D=Math.hypot(m.width+16,m.height+16)+2;}
 if(D>inPx(budget))throw new Error(`ID exceeds allocated node area: ${data.id}`);
 const paint=state==='neutral'?{fill:C.background,stroke:policy.neutral_graph_stroke}:policy.semantic[state];
 const box={left:inPx(cx)-D/2,top:inPx(cy)-D/2,width:D,height:D};
 const a=s.shapes.add({geometry:'ellipse',name:`graph_${graph}_node_${data.id}_state_${state}`,position:box,fill:color(paint.fill),line:{style:'solid',fill:color(paint.stroke),width:pt(1)}});
 a.text=label;a.text.style={typeface:'Roboto',fontSize:pt(12),color:'#000000',alignment:'center',verticalAlignment:'middle',insets:0,autoFit:'none',wrap:'none'};
 const rec={id:data.id,fullLabel:data.label,displayLabel:label,state,shapeId:a.id,box,center:{x:inPx(cx),y:inPx(cy)},font:'Roboto',fontPt:12,measured:m,paddingPx:8,safetyPx:2,requiredDiameterPx:D};
 measurements.push({...rec,slide:meta.length,graph});meta.at(-1).nodes.push(rec);return a;
}
function edges(s,graph,objects,edgeList,{horizontal=false}={}){
 for(const [from,to] of edgeList){
  const a=s.shapes.connect(objects[from],objects[to],{kind:'straight',fromSide:horizontal?'right':'bottom',toSide:horizontal?'left':'top',line:{style:'solid',fill:color(policy.neutral_graph_stroke),width:pt(.75)},tail:{type:'triangle',width:'sm',length:'sm'}});
  a.name=`graph_${graph}_edge_${from}_to_${to}`;meta.at(-1).edges.push({from,to,name:a.name,shapeId:a.id});
 }
}
function line(s,name,x1,y1,x2,y2,fill=C.muted_accent,width=.5){
 const a=s.shapes.add({geometry:'connector',kind:'straight',position:{left:inPx(x1),top:inPx(y1),width:inPx(x2-x1),height:inPx(y2-y1)},line:{style:'solid',fill:color(fill),width:pt(width)}});a.name=name;return a;
}
function table(s,key,values,x,y,w,rowH,colW,{activeRow=-1}={}){
 const t=s.tables.add({rows:values.length,columns:values[0].length,left:inPx(x),top:inPx(y),width:inPx(w),height:inPx(rowH*values.length),columnWidths:colW.map(inPx),values});
 t.name=`table_${key}`;t.styleOptions={headerRow:false,bandedRows:false,bandedColumns:false};
 t.borders.assign({style:'solid',fill:'none',width:0});
 t.cells.block({row:0,column:0,rowCount:values.length,columnCount:values[0].length}).assign({margins:{left:5,right:5,top:3,bottom:3}});
 for(let r=0;r<values.length;r++){
  t.rows[r].height=inPx(rowH);
  for(let c=0;c<values[0].length;c++){
   const cell=t.getCell(r,c);cell.fill=r===0?color(C.soft_surface):r===activeRow?color(policy.semantic.active.fill):'#FFFFFF';
   cell.text.style={typeface:'Roboto',fontSize:pt(12),bold:r===0,color:'#000000',alignment:c===0?'left':'center',verticalAlignment:'middle',autoFit:'none',wrap:'none'};
  }
  line(s,`s${meta.length}_rule_${key}_${r}`,x,y+(r+1)*rowH,x+w,y+(r+1)*rowH,r===0?C.muted_accent:C.soft_surface,.5);
 }
 meta.at(-1).tables.push({key,values,x,y,w,rowH,colW,activeRow});return t;
}
// 1: Family tree; error is a fixture record with an invalid date, not an edge change.
{
 const s=newSlide('Cây gia phả và trạng thái',1);
 text(s,'s01_body_direction','Quan hệ cha/mẹ → con',.89,1.33,5,.28);
 const defs=[{id:'G01',label:'An',cx:2.3,cy:2,state:'visited'},{id:'G02',label:'Bình',cx:4,cy:2,state:'neutral'},{id:'G03',label:'Chi',cx:3.15,cy:3.1,state:'active'},{id:'G04',label:'Dũng',cx:6.2,cy:3.1,state:'unvisited'},{id:'G05',label:'Em',cx:2.3,cy:4.2,state:'result'},{id:'G06',label:'Nguyễn Thị Minh Châu',cx:4.85,cy:4.2,state:'error',invalidDate:'31/02/2000'}];
 const es=[['G01','G03'],['G02','G03'],['G03','G05'],['G03','G06'],['G04','G06']];
 const objs={};for(const d of defs)objs[d.id]=node(s,'family',d,d.state,d.cx,d.cy);edges(s,'family',objs,es);
 fixture.family={nodes:defs,edges:es,stateReasons:{G01:'Đã thăm trong fixture',G02:'Trung tính: không gán trạng thái',G03:'Đang xét',G04:'Chưa thăm',G05:'Thuộc kết quả giả lập',G06:'Bản ghi mẫu có ngày 31/02/2000 không hợp lệ'}};
 text(s,'s01_body_key_head','Tên đầy đủ',7.05,1.98,2.05,.36,{font:'Prata',size:20});
 text(s,'s01_body_key_1','G06: Nguyễn Thị',7.05,2.52,2.05,.28);
 text(s,'s01_body_key_2','Minh Châu',7.05,2.80,2.05,.28);
 text(s,'s01_body_error_1','Lỗi dữ liệu mẫu:',7.05,3.40,2.05,.28);
 text(s,'s01_body_error_2','ngày 31/02/2000',7.05,3.68,2.05,.28);
 const keys=['active','error','unvisited','visited','result'];
 for(const [i,k] of keys.entries()){
  const x=.91+i*1.70,paint=policy.semantic[k];
  s.shapes.add({geometry:'ellipse',name:`s01_legend_${k}`,position:{left:inPx(x),top:inPx(4.88),width:16,height:16},fill:color(paint.fill),line:{style:'solid',fill:color(paint.stroke),width:pt(1)}});
  text(s,`s01_body_legend_${k}`,paint.label,x+.25,4.84,1.40,.28);
 }
}
// 2-3: deterministic BFS fixture, two consecutive active states on identical coordinates.
{
 const defs=[{id:'A',label:'A',cx:1.85,cy:2.90},{id:'B',label:'B',cx:3.25,cy:2.08},{id:'C',label:'C',cx:3.25,cy:3.72},{id:'D',label:'D',cx:4.65,cy:2.90}];
 const es=[['A','B'],['A','C'],['B','D'],['C','D']];
 const snapshots=[{current:'A',queue:[],states:{A:'active',B:'unvisited',C:'unvisited',D:'unvisited'},parents:{A:'—',B:'—',C:'—',D:'—'}},{current:'B',queue:['C'],states:{A:'visited',B:'active',C:'unvisited',D:'unvisited'},parents:{A:'—',B:'A',C:'A',D:'—'}}];
 fixture.trace={nodes:defs,edges:es,frames:snapshots,definition:'BFS processing-state fixture: Unvisited means not yet taken for processing; queue can contain unprocessed nodes. Snapshots occur immediately after dequeue. Not a repository execution.'};
 for(const [i,snap] of snapshots.entries()){
  const s=newSlide(`Duyệt đồ thị: bước ${i+1}`,i+2);
  text(s,`s${i+2}_body_current`,`Đang xét ${snap.current}; hàng đợi: ${snap.queue.length?snap.queue.join(', '):'rỗng'}`,.89,1.33,8,.28);
  const objs={};for(const d of defs)objs[d.id]=node(s,'trace',d,snap.states[d.id],d.cx,d.cy);edges(s,'trace',objs,es,{horizontal:true});
  const values=[['Node','Trạng thái','Cha'],...defs.map(d=>[d.id,policy.semantic[snap.states[d.id]].label,snap.parents[d.id]])];
  table(s,`trace_step${i+1}`,values,5.70,1.95,3.45,.34,[.55,2.20,.70],{activeRow:defs.findIndex(d=>d.id===snap.current)+1});
  text(s,`s${i+2}_body_code1`,'u = dequeue(Q)',5.72,3.94,3.42,.28,{font:'Consolas',size:14});
  text(s,`s${i+2}_body_code2`,'state[u] = ACTIVE',5.72,4.25,3.42,.28,{font:'Consolas',size:14});
  text(s,`s${i+2}_body_code3`,'// Duyệt đỉnh kế tiếp',5.72,4.56,3.42,.28,{font:'Consolas',size:14});
  text(s,`s${i+2}_body_caption`,'Chưa thăm = chưa lấy ra xử lý. Cạnh theo adjacency mẫu.',.89,4.91,8.2,.28);
 }
}
// 4: compact native table + native chart with exactly the same synthetic data.
{
 const s=newSlide('Bảng gọn và biểu đồ so sánh',4);
 text(s,'s04_body_unit','Lượt xử lý giả lập',.89,1.33,8,.28);
 table(s,'comparison',[['Phương án','Lượt'],['A','8'],['B','5'],['C','7']],.89,2.02,3.25,.38,[2.25,1.0]);
 const ch=s.charts.add('bar',{position:{left:inPx(4.85),top:inPx(1.86),width:inPx(4.28),height:inPx(2.70)},categories:fixture.comparison.categories,series:[{name:'Lượt xử lý',values:fixture.comparison.values,fill:color(C.muted_accent),line:{style:'solid',fill:'none',width:0},points:[{idx:1,fill:'#000000',line:{style:'solid',fill:'none',width:0}}]}],hasLegend:false,barOptions:{direction:'column',grouping:'clustered',varyColors:false,gapWidth:95},xAxis:{visible:true,majorGridlines:null,minorGridlines:null,line:{style:'solid',fill:'none',width:0},textStyle:{fill:'#000000',fontSize:pt(12)}},yAxis:{visible:false,min:0,max:10,textStyle:{fill:'#000000',fontSize:pt(12)},line:{style:'solid',fill:'none',width:0},majorGridlines:null,minorGridlines:null},dataLabels:{showValue:true,position:'outEnd',textStyle:{fill:'#000000',fontSize:pt(12)}},chartFill:'#FFFFFF',plotAreaFill:'#FFFFFF',chartLine:{style:'solid',fill:'none',width:0},plotAreaLine:{style:'solid',fill:'none',width:0}});
 ch.name='chart_comparison';applyPresentationChartFont(ch,{fontFamily:'Roboto'});
 text(s,'s04_body_caption','Dữ liệu mẫu để kiểm tra thiết kế, không phải benchmark.',.89,4.91,8.2,.28);
}
await fs.writeFile(path.join(root,'fixture.json'),JSON.stringify(fixture,null,2));
await fs.writeFile(path.join(root,'measurement-evidence.json'),JSON.stringify({method:'skia-canvas actual font metrics after embedded font registration',availableFonts:FontLibrary.families.filter(x=>/Prata|Roboto|Consolas/.test(x)),nodes:measurements,slides:meta},null,2));
const candidate=path.join(build,'candidate.pptx');
await (await PresentationFile.exportPptx(p)).save(candidate);
const final=path.join(out,`design-system-proof-${revision}.pptx`);
const finalized=await finalizePresentation({workspaceDir:root,candidatePath:candidate,finalPath:final,pythonExecutable:PY,integrityValidatorPath:path.join(SKILL,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(SKILL,'container_tools/inspect_presentation_layout_geometry.py'),layoutArgs:['--expected-slide-size-emu','9144000,5143500','--validate-heading-fit','--require-native-table-slide','2','--require-native-table-slide','3','--require-native-table-slide','4','--approved-redundant-chart-slide','4'],explicitTotalSlideCount:4,requiredNativeTableOwnerSlides:[2,3,4],requiredNativeChartOwnerSlides:[4],materializeLiteralChartWorkbooks:true,fontPolicy:{basis:'user_request',families:['Prata','Roboto','Consolas']},verifyArtifactToolImport:true,receiptPath:path.join(build,'finalizer-validation.json')});
console.log('Finalized',JSON.stringify(finalized));
// Render the exported final PPTX, not only the in-memory authoring model.
const q=await PresentationFile.importPptx(await FileBlob.load(final));
const pngDir=path.join(root,'renders',revision);await fs.mkdir(pngDir,{recursive:true});
for(const [i,s] of q.slides.items.entries()){
 const stem=`slide-${String(i+1).padStart(2,'0')}`;
 const png=await q.export({slide:s,format:'png',scale:2});await fs.writeFile(path.join(pngDir,stem+'.png'),new Uint8Array(await png.arrayBuffer()));
 const layout=await s.export({format:'layout',detail:'full'});await fs.writeFile(path.join(pngDir,stem+'.layout.json'),await layout.text());
 console.log('Rendered final',i+1);
}
await fs.writeFile(path.join(root,'build-result.json'),JSON.stringify({revision,finalPptx:final,renderDir:pngDir,slides:4,finalizerReceipt:path.join(build,'finalizer-validation.json')},null,2));
