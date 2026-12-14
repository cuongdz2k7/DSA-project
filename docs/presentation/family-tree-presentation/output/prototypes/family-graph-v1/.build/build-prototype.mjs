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
const fixture={kind:'synthetic, approved prototype fixture; not Java execution',persons:people,edges,genderApproval:'User selected A/C MALE; B/D FEMALE; E/F UNKNOWN in this turn',sources:{sectionPlan:'C:/Users/Cuong/.codex/plans/01a15f3d-0b30-7c62-b217-b0d6fca39e32/01a1600d-1199-7cb2-9c3a-de0994213a57/PLAN.md',storyboard:'C:/Users/Cuong/.codex/plans/01a15f3d-0b30-7c62-b217-b0d6fca39e32/01a16015-a1bb-7313-bd20-4a3e9ad3ca3e/PLAN.md'}};
const nodeSpec={circle:true,font:'Roboto',lines:[{role:'Person ID',fontPt:14,bold:true},{role:'Gender',fontPt:12,bold:false}],displayMapping:{UNKNOWN:'UNK',MALE:'MALE',FEMALE:'FEMALE'},colorMeaning:'semantic state only, never gender',paddingPx:8,safetyPx:4,scope:'graph_model nodes, N3 frames in family-graph-v1 only',approval:'User explicitly selected ID 14 pt; Gender 12 pt in this turn',reason:'two-line hierarchy while keeping the smaller line at the approved 12 pt floor',sourceGenderUnchanged:true};
const notesBase='Prototype N1–N3 only. Synthetic fixture, not an execution trace. Source: Section Plan and Visual Storyboard identified in fixture.json; model-contract.md for Person and parent→child convention. User approved genders and node ID14 bold/Gender12 regular. No claims about DAG validation, adjacency list, relationship query results or runtime performance are presented.';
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
 txt(s,'body_fixture','Ví dụ giả định · 6 người, 5 quan hệ',.89,5.04,3.60,.26);
 txt(s,'body_page',String(frames.length).padStart(2,'0'),8.70,5.04,.43,.26,{align:'right'});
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
const positions={A:[5.02,2.25],B:[7.32,2.25],C:[5.02,3.50],D:[7.32,3.50],E:[5.02,4.65],F:[8.56,4.65]};
function graph(s,edgeSubset=[],active=[]){
 const objects={};
 for(const a of people){
  const gender=a.gender==='UNKNOWN'?'UNK':a.gender;
  const idM=measure(a.id,'Roboto',14,true),gM=measure(gender,'Roboto',12,false);
  const blockW=Math.max(idM.width,gM.width),blockH=pt(14)*1.1+pt(12)*1.1;
  const paddedW=blockW+16,paddedH=blockH+16;
  const d=Math.hypot(paddedW,paddedH)+4;const [x,y]=positions[a.id];
  const aShape=s.shapes.add({geometry:'ellipse',name:`graph_model_node_${a.id}_state_${active.includes(a.id)?'active':'neutral'}`,position:{left:px(x)-d/2,top:px(y)-d/2,width:d,height:d},fill:'#'+(active.includes(a.id)?palette.active:palette.white),line:{style:'solid',fill:'#'+(active.includes(a.id)?palette.activeStroke:palette.stroke),width:pt(1)}});
  aShape.text.style={typeface:'Roboto',fontSize:pt(12),color:'#000000',alignment:'center',verticalAlignment:'middle',insets:0,autoFit:'none',wrap:'none',lineSpacing:1.1};
  aShape.text.set([{spaceBefore:0,spaceAfter:0,runs:[{run:a.id,style:{typeface:'Roboto',fontSize:'14pt',bold:true,color:'#000000'}}]},{spaceBefore:0,spaceAfter:0,runs:[{run:gender,style:{typeface:'Roboto',fontSize:'12pt',bold:false,color:'#000000'}}]}]);
  const rec={id:a.id,gender:a.gender,displayGender:gender,shapeId:aShape.id,center:{x:px(x),y:px(y)},diameter:d,idMeasure:idM,genderMeasure:gM,blockW,blockH,paddedW,paddedH,state:active.includes(a.id)?'active':'neutral'};
  frames.at(-1).nodes.push(rec);measurements.push({slide:frames.length,...rec});objects[a.id]=aShape;
 }
 for(const [from,to] of edgeSubset){
  const anchors=from==='A'&&to==='D'?{fromIdx:5,toIdx:1}:from==='B'&&to==='C'?{fromIdx:3,toIdx:7}:{fromSide:'bottom',toSide:'top'};
  const a=s.shapes.connect(objects[from],objects[to],{kind:'straight',...anchors,line:{style:'solid',fill:'#'+(edgeSubset.length===1?palette.activeStroke:palette.stroke),width:pt(1)},tail:{type:'triangle',width:'sm',length:'sm'}});
  a.name=`graph_model_edge_${from}_to_${to}`;
  frames.at(-1).edges.push({from,to,name:a.name,shapeId:a.id,route:from==='A'&&to==='D'?'straight ellipse sites5→1':from==='B'&&to==='C'?'straight ellipse sites3→7':'straight bottom-to-top'});
 }
 txt(s,'body_gender_key','UNK = UNKNOWN',6.65,5.04,1.80,.25);
}
// N1: records first, then one direct relation and its IDs.
{
 const s=slide('N1','records','Bản ghi lưu từng quan hệ','Mỗi dòng cho biết điều gì về một người hoặc một quan hệ?',
 'Đây là dữ liệu giả định. Hai bảng lưu người và từng quan hệ cha/mẹ–con trực tiếp; ID dùng để nối đúng người. Gender là thuộc tính, không mã hóa bằng màu. UNK chỉ là cách hiển thị UNKNOWN.',
 'Nhìn rõ records đang chứa người và quan hệ trực tiếp.');
 records(s);aside(s,'Dữ liệu đang có',['Mỗi ID là một người.','Mỗi hàng quan hệ ghi','một cha/mẹ và một con.','F chưa có quan hệ','được ghi nhận.']);
}
{
 const s=slide('N1','direct-record','ID nối người với quan hệ','Đối chiếu hàng C–E với hai người có ID tương ứng.',
 'Hàng được chọn khẳng định C là cha/mẹ của E. C và E xuất hiện ở bảng người bằng cùng ID. Nó chưa mô tả toàn bộ tổ tiên của E.',
 'Hiểu một quan hệ trực tiếp và vai trò của ID.');
 records(s,{persons:[3,5],relations:[5]});aside(s,'Đang đối chiếu',['C là cha/mẹ của E.','ID C và E nối hàng này','với đúng người.','Còn thế hệ trước C?']);
}
// N2: successive record lookups, without graph formalization or query algorithms.
{
 const s=slide('N2','parent-E','Tìm tổ tiên bắt đầu từ E','Tình huống giả định: muốn xem tổ tiên của E đến ông/bà.',
 'Có thể truy xuất trực tiếp trên records. Bắt đầu với E: hàng C–E cho biết cha/mẹ C. Muốn tiếp tục tới ông/bà phải tìm các hàng có C ở cột Con. Đây là suy luận minh họa, không là trace của Java.',
 'Nhận ra câu hỏi nhiều thế hệ cần nối tiếp việc tra cứu.');
 records(s,{persons:[5],relations:[5]});aside(s,'Đã xác định',['Cha/mẹ của E: C.','Để tìm ông/bà của E,','cần tra tiếp cha/mẹ C.']);
}
{
 const s=slide('N2','parents-C','Đi qua C để tìm thế hệ trước','Giữ kết quả vừa tìm được, rồi tra các quan hệ có Con = C.',
 'Sau khi tìm được C, hai hàng A–C và B–C cung cấp thế hệ tiếp theo. Không tạo quan hệ trực tiếp A–E hoặc B–E mới. Chúng là quan hệ gián tiếp suy ra qua C.',
 'Thấy sự phụ thuộc giữa hai lượt tra cứu và vai trò người trung gian.');
 records(s,{persons:[1,2,3],relations:[1,2]});aside(s,'Nối các bản ghi',['Đã biết: C là cha/mẹ E.','Tra tiếp: A và B là','cha/mẹ của C.','Suy ra: A, B là','ông/bà của E.']);
}
{
 const s=slide('N2','joined-records','Câu trả lời cần nối các bản ghi','Phạm vi đang xét: E, cha/mẹ và ông/bà của E.',
 'Ba hàng C–E, A–C và B–C cùng làm căn cứ. D có liên hệ gia đình nhưng không là tổ tiên của E trong ví dụ này; F chưa có quan hệ được ghi. Records đã chứa dữ liệu đủ cho suy luận này. Nhu cầu là biểu diễn và tổ chức việc nối quan hệ nhất quán, không khẳng định records không thể truy xuất.',
 'Thiết lập nhu cầu mô hình hóa trước khi đưa vào định nghĩa graph.');
 records(s,{persons:[1,2,3,5],relations:[1,2,5]});aside(s,'Cần giữ nhất quán',['Đúng người theo ID.','Đúng chiều quan hệ.','Đúng phạm vi thế hệ.','Có bản ghi làm căn cứ.']);
}
// N3: records -> six vertices -> one edge -> complete graph.
{
 const s=slide('N3','vertices','Mỗi người trở thành một đỉnh','Đang ánh xạ: 6 người → 6 đỉnh; chưa ánh xạ các cạnh.',
 'Một circle ứng với một Person ID, bên dưới là gender; UNKNOWN giữ nguyên trong dữ liệu và được viết UNK khi hiển thị. F vẫn có một đỉnh dù không có cạnh. Những vị trí này chỉ là bố cục minh họa, không phải chính sách thế hệ của thuật toán.',
 'Ánh xạ đủ mỗi người vào một đỉnh và giữ thuộc tính gender.');
 txt(s,'body_people_head','Bản ghi người',.89,1.74,2.30,.33,{font:'Prata',size:20});
 table(s,'persons',personRows,.89,2.16,2.30,.35,[.70,1.60]);graph(s);
}
{
 const s=slide('N3','one-edge','Quan hệ trực tiếp tạo cạnh','Đang ánh xạ: 1/5 quan hệ — C là cha/mẹ của E.',
 'Hàng C–E được biểu diễn bằng cạnh C→E. Arrowhead chỉ vào con E, không đảo chiều vì ta từng đọc records theo chiều đi lên tổ tiên. Các cạnh khác chưa được ánh xạ trong frame này, không phải bị loại khỏi dữ liệu.',
 'Hiểu ý nghĩa hướng cạnh từ một quan hệ cụ thể.');
 txt(s,'body_edge_head','Bản ghi quan hệ',.89,1.74,2.30,.33,{font:'Prata',size:20});
 table(s,'relations',edgeRows,.89,2.16,2.30,.35,[1.35,.95],[5]);graph(s,[['C','E']],['C','E']);
 txt(s,'body_direction','Cạnh: cha/mẹ → con',.89,4.59,3.05,.29);
}
{
 const s=slide('N3','complete','Đồ thị giữ nguyên các quan hệ','Ánh xạ hoàn tất: 6 đỉnh, 5 cạnh; chiều cạnh cha/mẹ → con.',
 'Mô hình G=(V,E): mỗi người là một đỉnh có ID tương ứng, mỗi quan hệ cha/mẹ–con là một cạnh có hướng. Hai bảng records vẫn có thể là dữ liệu lưu trữ; mô hình đồ thị không tự khẳng định một cách lưu luôn tối ưu. Dừng tại đây, chưa trình bày query, DAG hoặc adjacency list.',
 'Chốt đồ thị có hướng là cách diễn đạt cấu trúc quan hệ vừa truy xuất.');
 txt(s,'body_edge_head','Bản ghi quan hệ',.89,1.74,2.30,.33,{font:'Prata',size:20});
 table(s,'relations',edgeRows,.89,2.16,2.30,.35,[1.35,.95]);graph(s,edges);
 txt(s,'body_definition','G = (V, E)',.89,4.37,2.9,.34,{font:'Prata',size:20});
 txt(s,'body_sets','V: người · E: quan hệ',.89,4.75,3.0,.25);
}
await fs.writeFile(path.join(root,'fixture.json'),JSON.stringify(fixture,null,2));
await fs.writeFile(path.join(root,'node-specification.json'),JSON.stringify(nodeSpec,null,2));
await fs.writeFile(path.join(root,'slide-list.json'),JSON.stringify({prototypeOnly:true,scope:['N1','N2','N3'],animation:'none; static frames',frames},null,2));
await fs.writeFile(path.join(stage,'measurement-evidence.json'),JSON.stringify({method:'actual font measurements using skia-canvas; not PowerPoint',fonts:FontLibrary.families.filter(x=>/Prata|Roboto/.test(x)),nodes:measurements,frames},null,2));
await (await PresentationFile.exportPptx(p)).save(path.join(stage,'authored.pptx'));
console.log(JSON.stringify({ok:true,revision,slides:frames.length,stage}));
