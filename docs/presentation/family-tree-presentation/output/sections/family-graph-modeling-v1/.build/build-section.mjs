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
const notesBase='Full Family Graph Modeling section, N1–N9. Synthetic fixture, not an execution trace. Source: Section Plan and Visual Storyboard identified in fixture.json; model-contract.md for Person and parent→child convention. User approved genders and node ID14 bold/Gender12 regular. Results and partial builds are explanatory illustrations according to the contract, not Java execution. No legal, medical or genetic diagnosis is inferred. No claim that graph is always the optimal storage method.';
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
 txt(s,'body_fixture','Source: Ví dụ giả định · A–F',.89,5.04,3.20,.26);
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
 'Mô hình G=(V,E): mỗi người là một đỉnh có ID tương ứng, mỗi quan hệ cha/mẹ–con là một cạnh có hướng. Hai bảng records vẫn có thể là dữ liệu lưu trữ; mô hình đồ thị không tự khẳng định một cách lưu luôn tối ưu. Tiếp theo dùng cùng mô hình để chỉ rõ phạm vi và bằng chứng của hai ứng dụng truy vấn.',
 'Chốt đồ thị có hướng là cách diễn đạt cấu trúc quan hệ vừa truy xuất.');
 txt(s,'body_edge_head','Bản ghi quan hệ',.89,1.74,2.30,.33,{font:'Prata',size:20});
 table(s,'relations',edgeRows,.89,2.16,2.30,.35,[1.35,.95]);graph(s,edges);
 txt(s,'body_definition','G = (V, E)',.89,4.37,2.9,.34,{font:'Prata',size:20});
 txt(s,'body_sets','V: người · E: quan hệ',.89,4.75,3.0,.25);
}

// N4 — same model, different queries; only final results/evidence, no algorithm trace.
{
 const s=slide('N4','ancestor-view','Phạm vi query chọn một phần graph','Tổ tiên của E · 3 đời tính cả E · hướng ANCESTORS.',
 'Mô hình giữ nguyên sáu người và năm quan hệ. View tổ tiên của E có E,C,A,B và ba cạnh liên quan. D không phải tổ tiên của E; F chưa có quan hệ được ghi nhận. Minh họa kết quả theo contract, không là output đã chạy. DESCENDANTS đi xuống; BOTH hợp hai hướng theo phạm vi, không đi đổi hướng tùy ý.',
 'Hiểu query tạo một view có phạm vi, không lấy toàn bộ thành phần liên thông.');
 graph(s,edges,[],{states:{A:'result',B:'result',C:'result',E:'result'},edgeStates:{A_C:'result',B_C:'result',C_E:'result'}});
 txt(s,'body_query_head','Gia phả của E',.89,1.88,3.1,.36,{font:'Prata',size:20});
 ['Người: E, C, A, B.','E: bản thân.','C: cha/mẹ.','A, B: ông/bà.','D, F: ngoài view này.'].forEach((t,i)=>txt(s,'body_query_'+i,t,.89,2.50+i*.39,3.2,.30));
 txt(s,'body_legend','Xanh lá: thuộc kết quả',.89,4.61,3.2,.28);
}
{
 const s=slide('N4','common-A','Đường đi cung cấp bằng chứng','E và D có tổ tiên chung trong phạm vi 3 đời được ghi nhận không?',
 'Reset kết quả query trước. Đọc ngược chiều lưu cạnh: E lên C rồi A, D lên A. A là một tổ tiên chung; đây mới là một nhánh chứng minh, chưa khẳng định tìm hết. Graph vẫn lưu các cạnh cha/mẹ→con, không thêm E→C hoặc D→A thành cạnh mới.',
 'Phân biệt kết luận về quan hệ với đường đi làm bằng chứng.');
 graph(s,edges,[],{states:{A:'result',C:'active',D:'active',E:'active'},edgeStates:{A_C:'active',A_D:'active',C_E:'active'}});
 txt(s,'body_common_head','Qua tổ tiên A',.89,1.88,3.2,.36,{font:'Prata',size:20});
 ['Đọc lên tổ tiên:','E → C → A','D → A','Mới một nhánh chứng minh.','Còn nhánh nào khác?'].forEach((t,i)=>txt(s,'body_common_'+i,t,.89,2.45+i*.39,3.2,.30));
}
{
 const s=slide('N4','common-AB','Hai tổ tiên chung có đủ bằng chứng','Cùng dữ liệu, cùng giới hạn: E/D, tối đa 2 cạnh đi lên từ mỗi người.',
 'Tổ tiên chung trong ví dụ là A và B. Các path theo contract: E-C-A; D-A; E-C-B; D-B. Mỗi path đi từ source lên ancestor ngược cạnh lưu, dài tối đa hai cạnh vì ba đời tính cả source. Không suy ra tỷ lệ di truyền hoặc kết luận cận huyết pháp luật/y khoa.',
 'Thấy tập tổ tiên chung và toàn bộ bốn đường chứng minh trong phạm vi.');
 graph(s,edges,[],{states:{A:'result',B:'result',D:'active',E:'active'},edgeStates:Object.fromEntries(edges.map(([a,b])=>[a+'_'+b,'active']))});
 txt(s,'body_common_head','Tổ tiên chung: A, B',.89,1.88,3.4,.36,{font:'Prata',size:20});
 ['Đọc lên tổ tiên:','E → C → A; D → A','E → C → B; D → B','Mỗi path không quá 2 cạnh.'].forEach((t,i)=>txt(s,'body_common_'+i,t,.89,2.48+i*.40,3.4,.30));
 txt(s,'body_common_result','Xanh lá: tổ tiên chung',.89,4.47,3.3,.28);
}
{
 const s=slide('N4','query-contracts','Hai query trả hai dạng kết quả','Cùng graph nền; câu hỏi quyết định phạm vi và bằng chứng cần trả.',
 'Family query có target, số đời và hướng ANCESTORS/DESCENDANTS/BOTH; trả người, quan hệ và nhãn so với target. Relationship query dùng phạm vi ba đời của project; trả tổ tiên chung, paths và evidence. Không tìm thấy trong phạm vi không có nghĩa không có quan hệ ngoài phạm vi hoặc dữ liệu chưa ghi. Đây không là kết luận theo pháp luật/y khoa.',
 'Chốt khác biệt giữa family view và tổ tiên chung, cùng giới hạn kết luận.');
 table(s,'query_summary',[['Truy vấn','Kết quả trên ví dụ','Bằng chứng / cấu trúc'],['Tổ tiên E, 3 đời','E, C, A, B','Người, cạnh, nhãn'],['Tổ tiên chung E/D','A, B','4 đường đi + quan hệ']],.89,2.05,8.23,.50,[2.50,2.50,3.23]);
 txt(s,'body_limit_head','Kết luận có giới hạn',.89,3.93,6,.37,{font:'Prata',size:20});
 txt(s,'body_limit1','Chỉ trong dữ liệu và phạm vi truy vấn đã định nghĩa.',.89,4.40,8,.29);
 txt(s,'body_limit2','Không phải kết luận cận huyết theo pháp luật hoặc y khoa.',.89,4.73,8,.29);
}
// N5 — one explicit counterexample, followed by restoration of the base graph.
{
 const s=slide('N5','counterexample','Một cạnh có thể làm sai nghĩa tổ tiên','Phản ví dụ giả định: thêm E → A; đây không phải dữ liệu gốc.',
 'Từ A→C→E, thêm E→A tạo chu trình có hướng A→C→E→A. A trở thành tổ tiên của chính A, trái ý nghĩa quan hệ tổ tiên. Cạnh đỏ là giả định dùng để phản chứng; không thêm nó vào fixture gốc. Chưa nói cách phát hiện chu trình bằng thuật toán.',
 'Hiểu vì sao mô hình gia phả phải tránh chu trình có hướng.');
 graph(s,[...edges,['E','A']],['A','C','E'],{edgeStates:{A_C:'active',C_E:'active',E_A:'error'}});
 txt(s,'body_cycle_head','Đọc theo mũi tên',.89,1.88,3.3,.36,{font:'Prata',size:20});
 ['A → C → E → A','A trở thành tổ tiên','của chính mình.','Đỏ: cạnh giả định E → A.','Cấu trúc này không hợp lệ.'].forEach((t,i)=>txt(s,'body_cycle_'+i,t,.89,2.50+i*.39,3.35,.30));
}
{
 const s=slide('N5','restored-DAG','DAG loại chu trình có hướng','Đã bỏ cạnh giả định E → A; trở về đúng 5 quan hệ gốc.',
 'Graph gốc không có chu trình có hướng nên là DAG. DAG là directed acyclic graph. Đây là điều kiện cần, không thay cho các ràng buộc ID, cạnh, query và nghiệp vụ khác. Tên DAG xuất hiện sau khi người nghe đã thấy mâu thuẫn cần tránh.',
 'Chốt định nghĩa DAG và khôi phục dữ liệu trước khi so sánh tree.');
 graph(s,edges);
 txt(s,'body_dag_head','DAG',.89,1.88,3.3,.36,{font:'Prata',size:20});
 ['Đồ thị có hướng','không có chu trình có hướng.','Đây là điều kiện cần,','chưa thay mọi quy tắc','kiểm tra dữ liệu khác.'].forEach((t,i)=>txt(s,'body_dag_'+i,t,.89,2.50+i*.39,3.35,.30));
}
// N6 — multiple parents, ignored orientation, disconnected component.
{
 const s=slide('N6','multiple-parents','Một người có thể có nhiều phụ huynh','So sánh với cây có gốc, cạnh hướng từ gốc xuống con.',
 'C có hai cạnh vào A→C và B→C. Trong cây có gốc hướng ra, mỗi đỉnh không gốc có một parent. Mô hình gia phả của project không buộc một parent hoặc một gốc duy nhất. Không suy từ nhiều phụ huynh ra chu trình có hướng.',
 'Hiểu vì sao DAG không mặc định là rooted tree.');
 graph(s,edges,['A','B','C'],{edgeStates:{A_C:'active',B_C:'active'}});
 txt(s,'body_tree_head','Hai phụ huynh của C',.89,1.88,3.4,.36,{font:'Prata',size:20});
 ['A → C và B → C.','Giữ một người C,','giữ đủ hai quan hệ.','Không nhân đôi C','để ép hình thành cây.'].forEach((t,i)=>txt(s,'body_tree_'+i,t,.89,2.48+i*.39,3.4,.30));
}
{
 const s=slide('N6','ignore-orientation','Bỏ hướng làm đổi cách đọc vòng','Giữ nguyên arrowhead: chỉ đang đối chiếu cách đọc có hướng và bỏ hướng.',
 'A-C-B-D-A khép kín nếu bỏ hướng. Nó không phải đường có hướng: từ C không có cạnh đi đến B, và từ D không có cạnh đi đến A. Cạnh giao nhau cũng không tạo node hoặc quan hệ mới. Không xóa hoặc đảo arrowhead để minh họa.',
 'Phân biệt vòng trong graph bỏ hướng với chu trình có hướng.');
 graph(s,edges,[],{edgeStates:{A_C:'active',B_C:'active',A_D:'active',B_D:'active'}});
 txt(s,'body_orientation_head','Nếu bỏ qua hướng',.89,1.88,3.3,.36,{font:'Prata',size:20});
 ['A — C — B — D — A','Có vòng khi bỏ hướng.','Không có cạnh C → B.','Không có cạnh D → A.','Không là chu trình có hướng.'].forEach((t,i)=>txt(s,'body_orientation_'+i,t,.89,2.48+i*.39,3.4,.30));
}
{
 const s=slide('N6','isolated-F','Không liên thông vẫn có thể hợp lệ','F có bản ghi người, chưa có quan hệ nào được ghi nhận.',
 'F là một đỉnh không có cạnh trong ví dụ, không được xóa chỉ để làm sơ đồ gọn. Dữ liệu có thể chứa nhiều thành phần không liên thông. Không khẳng định F không có họ hàng trong thực tế; chỉ nói về dữ liệu đang có. Giữ F cho cả adjacency lists phía sau.',
 'Nhận ra mô hình không bắt buộc liên thông hoặc có một gốc.');
 graph(s,edges,['F']);
 txt(s,'body_f_head','Vẫn phải giữ F',.89,1.88,3.3,.36,{font:'Prata',size:20});
 ['Có người F trong dữ liệu.','Chưa ghi nhận cạnh của F.','Graph không bắt buộc','là một cây liên thông.','Không kết luận ngoài dữ liệu.'].forEach((t,i)=>txt(s,'body_f_'+i,t,.89,2.48+i*.39,3.4,.30));
}
// N7 — outgoing adjacency list, explicit partial-build marker.
const childrenFull=[['ID','children'],['A','C, D'],['B','C, D'],['C','E'],['D','∅'],['E','∅'],['F','∅']];
const parentsFull=[['ID','parents'],['A','∅'],['B','∅'],['C','A, B'],['D','A, B'],['E','C'],['F','∅']];
function adjFrame(step,state,title,prompt,values,selectedEdges,activeRows,speech,goal,bottom){
 const s=slide(step,state,title,prompt,speech,goal);
 txt(s,'body_adj_head',step==='N7'?'Danh sách con':'Danh sách cha/mẹ',.89,1.75,3.4,.36,{font:'Prata',size:20});
 table(s,step==='N7'?'children':'parents',values,.89,2.16,2.90,.35,[.70,2.20],activeRows);
 graph(s,edges,[],{edgeStates:Object.fromEntries(selectedEdges.map(([a,b])=>[a+'_'+b,'active']))});
 txt(s,'body_adj_note',bottom,.89,4.75,3.4,.27);
 return s;
}
adjFrame('N7','children-first','Nhóm cạnh theo người cha/mẹ','Đang dựng children: đã xét 1/5 cạnh, A → C.',
 [['ID','children'],['A','C'],...['B','C','D','E','F'].map(id=>[id,'Chưa dựng'])],[['A','C']],[1],
 'Mỗi cạnh p→c đưa c vào children[p]. Đang dựng mới một trong năm cạnh, A chưa được xem là hoàn tất. Chưa dựng khác với danh sách rỗng; không dùng ∅ cho hàng chưa xử lý. Đây là minh họa xây biểu diễn, không là execution trace.',
 'Thấy một cạnh được tổ chức vào outgoing adjacency list.','p → c: thêm c vào children[p]');
adjFrame('N7','children-A','Một hàng gom nhiều người con','Đang dựng children: đã xét A → C và A → D, chưa dựng các hàng khác.',
 [['ID','children'],['A','C, D'],...['B','C','D','E','F'].map(id=>[id,'Chưa dựng'])],[['A','C'],['A','D']],[1],
 'Hai cạnh cùng đầu A được nhóm vào một danh sách, không sinh người A thứ hai. Giữ graph gốc và mọi cạnh; highlight chỉ những cạnh đang đối chiếu với hàng A.',
 'Hiểu grouping theo khóa và tổng mục láng giềng.','children[A] = [C, D]');
adjFrame('N7','children-complete','Danh sách kề giữ đủ năm cạnh','Đã dựng children đầy đủ; ∅ nghĩa là không có con được ghi nhận.',
 childrenFull,[],[],
 'A có C,D; B có C,D; C có E; D,E,F rỗng. Sáu hàng ID và tổng năm mục láng giềng. Đây là biểu diễn khái niệm bằng ID; source FamilyTreeBuilder dùng childrenByParent chứa các ParentChildEdge.',
 'Đọc adjacency list hoàn chỉnh và giữ đỉnh không có cạnh.','Không tạo quan hệ mới.');
// N8 — reverse index, then full table.
{
 const s=adjFrame('N8','parents-first','Cùng cạnh cho hai cách tra cứu','Cạnh dữ liệu vẫn là C → E; chỉ mục ngược đặt C dưới khóa E.',
 [['ID','parents'],...['A','B','C','D'].map(id=>[id,'Chưa dựng']),['E','C'],['F','Chưa dựng']],[['C','E']],[5],
 'Quay lại nhu cầu tìm cha/mẹ của E. Có thể quét records; nếu tạo parents, cùng cạnh C→E được tổ chức dưới E. children[C]=[E], parents[E]=[C]. Không thêm hoặc đảo cạnh trong graph.',
 'Hiểu chỉ mục ngược thay cách truy cập chứ không thay quan hệ.','children[C]=[E]; parents[E]=[C]');
}
adjFrame('N8','parents-complete','Chỉ mục ngược giữ nguyên quan hệ','parents hỗ trợ lấy cha/mẹ trực tiếp; nhiều thế hệ vẫn cần truy xuất tiếp.',
 parentsFull,[],[],
 'A,B rỗng; C,D có A,B; E có C; F rỗng. Theo source, FamilyGraph lưu persons/edges và builder dựng chỉ mục hai chiều; không nói FamilyGraph đã chứa adjacency lists. Tra một list không đồng nghĩa tìm mọi tổ tiên trong O(1).',
 'Đọc chỉ mục ngược đầy đủ và phân biệt model với cấu trúc tra cứu.','Cùng 5 quan hệ, khóa tra khác.');
// N9 — count actual stored entries, then both indexes and scoped conclusion.
{
 const s=slide('N9','one-index-memory','Bộ nhớ theo đỉnh và cạnh','Đếm cấu trúc graph/chỉ mục; coi ID và tham chiếu có kích thước hằng số.',
 'Đặt n=|V|, m=|E|. Một adjacency list có phần quản lý n hàng và tổng m mục láng giềng. Trong ví dụ n=6,m=5. O(n+m) là bộ nhớ cấu trúc, không phải số byte của mọi thuộc tính hoặc bộ nhớ mọi thuật toán. Không suy từ việc đọc một hàng sang độ phức tạp tìm toàn bộ tổ tiên.',
 'Hiểu O(n+m) từ phép đếm cụ thể, không học thuộc công thức.');
 table(s,'children',childrenFull,.89,2.10,2.90,.35,[.70,2.20]);
 txt(s,'body_memory_head','Đếm những gì đã lưu',4.28,1.90,4.7,.36,{font:'Prata',size:20});
 ['n = |V| = 6 người','m = |E| = 5 quan hệ','Quản lý các hàng: O(n)','Tổng mục láng giềng: O(m)'].forEach((t,i)=>txt(s,'body_memory_'+i,t,4.28,2.55+i*.43,4.7,.30));
 txt(s,'body_memory_sum','O(n + m)',4.28,4.38,4.7,.40,{font:'Prata',size:20});
}
{
 const s=slide('N9','two-index-memory','Hai chỉ mục vẫn tốn O(n+m)','Mỗi chỉ mục tham chiếu cùng 5 quan hệ; không phát sinh 10 quan hệ mới.',
 'children và parents mỗi bên sáu hàng và năm mục láng giềng. Hai chỉ mục tăng hằng số nên vẫn O(n+m), kể cả giữ thêm danh sách cạnh gốc. Records vẫn là dữ liệu nền; graph làm rõ người và quan hệ; chỉ mục hỗ trợ truy xuất theo hai chiều. Không tuyên bố graph tối ưu hơn mọi storage khác. Kết thúc phần Family Graph Modeling, không chuyển thuật toán truy vấn chi tiết.',
 'Khép mạch records→graph→chỉ mục→truy xuất và giới hạn chi phí.');
 txt(s,'body_child_head','children',.89,1.73,2.7,.36,{font:'Prata',size:20});
 txt(s,'body_parent_head','parents',3.98,1.73,2.7,.36,{font:'Prata',size:20});
 table(s,'children',childrenFull,.89,2.16,2.70,.35,[.65,2.05]);
 table(s,'parents',parentsFull,3.98,2.16,2.70,.35,[.65,2.05]);
 txt(s,'body_total_head','Cùng dữ liệu',7.15,1.90,2.0,.36,{font:'Prata',size:20});
 ['2 × 6 hàng ID','2 × 5 mục kề','Tăng hằng số.','Vẫn O(n + m).','Records → graph','→ chỉ mục tra cứu.'].forEach((t,i)=>txt(s,'body_total_'+i,t,7.15,2.50+i*.36,2.02,.28));
}
await fs.writeFile(path.join(root,'fixture.json'),JSON.stringify(fixture,null,2));
await fs.writeFile(path.join(root,'node-specification.json'),JSON.stringify(nodeSpec,null,2));
await fs.writeFile(path.join(root,'slide-list.json'),JSON.stringify({sectionComplete:true,scope:['N1','N2','N3','N4','N5','N6','N7','N8','N9'],animation:'none; static frames',frames},null,2));
await fs.writeFile(path.join(stage,'measurement-evidence.json'),JSON.stringify({method:'actual font measurements using skia-canvas; not PowerPoint',fonts:FontLibrary.families.filter(x=>/Prata|Roboto/.test(x)),nodes:measurements,frames},null,2));
await (await PresentationFile.exportPptx(p)).save(path.join(stage,'authored.pptx'));
console.log(JSON.stringify({ok:true,revision,slides:frames.length,stage}));
