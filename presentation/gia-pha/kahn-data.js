/* Educational model: immutable semantic events, independent of the Java backend. */
(function(root){
'use strict';
const people=[['P01','MALE'],['P02','FEMALE'],['P03','MALE'],['P04','FEMALE'],['P05','MALE'],['P06','FEMALE'],['P07','FEMALE'],['P08','UNKNOWN']].map(([id,gender])=>({id,gender}));
const ids=people.map(p=>p.id),gender=Object.fromEntries(people.map(p=>[p.id,p.gender]));
const edges=[['P01','P05'],['P02','P05'],['P03','P06'],['P04','P06'],['P05','P07'],['P06','P07'],['P05','P08'],['P07','P08']];
const scattered={P01:[140,110],P02:[1050,140],P03:[340,560],P04:[720,90],P05:[510,280],P06:[130,400],P07:[1030,465],P08:[650,555]};
const topo=Object.fromEntries(ids.map((id,i)=>[id,[95+155*i,350]]));
const family={P01:[280,80],P02:[520,80],P03:[830,80],P04:[1070,80],P05:[420,255],P06:[950,255],P07:[740,430],P08:[740,600]};
const relationLevels={P01:[2,3],P02:[2,3],P03:[3],P04:[3],P05:[1,2],P06:[2],P07:[1],P08:[0]};
const roleLabels={P01:['Ông','Cụ ông'],P02:['Bà','Cụ bà'],P03:['Cụ ông'],P04:['Cụ bà'],P05:['Bố','Ông'],P06:['Bà'],P07:['Mẹ'],P08:['Bản thân']};
function makeTrace(){
 const indeg=Object.fromEntries(ids.map(id=>[id,0])),adj=Object.fromEntries(ids.map(id=>[id,[]]));
 edges.forEach(([p,c])=>{indeg[c]++;adj[p].push(c)});
 let state={type:'INIT',label:'Đếm số cạnh đi vào từng người',message:'Mỗi cạnh cha/mẹ → con đóng góp 1 vào indeg của người con.',queue:[],topoOrder:[],processed:[],removedEdges:[],indeg,current:null,edge:null,changes:[],layout:'scattered',success:false};
 const events=[],push=(type,label,message,extra={})=>{Object.assign(state,{type,label,message,changes:[],...extra});const s=JSON.parse(JSON.stringify(state));s.topOrder=s.topoOrder.slice();events.push(s)};
 push('INIT',state.label,state.message);
 state.queue=ids.filter(id=>indeg[id]===0);push('INIT_QUEUE','Đưa người có indeg 0 vào Q','Q bắt đầu với P01, P02, P03, P04 theo thứ tự người trong input.');
 while(state.queue.length){
  const u=state.queue.shift();state.current=u;state.edge=null;state.topoOrder.push(u);
  push('TAKE','Lấy '+u+' khỏi đầu Q',u+' không còn cạnh đi vào từ phần chưa xử lý. Thêm ID vào cuối topoOrder.');
  for(const child of adj[u]){
   state.edge=[u,child];const before=indeg[child];
   push('EDGE','Xét cạnh '+u+' → '+child,'Theo cạnh đi ra từ '+u+'. Người con bị tác động là '+child+'.');
   indeg[child]--;state.removedEdges.push(u+'>'+child);
   push('UPDATE','indeg('+child+'): '+before+' → '+indeg[child],'Đã xử lý cạnh '+u+' → '+child+'. Số cạnh đi vào còn lại giảm đúng 1.',{changes:[{parent:u,child,before,after:indeg[child]}]});
   if(indeg[child]===0){state.queue.push(child);push('ENQUEUE','Đưa '+child+' vào cuối Q','indeg('+child+') vừa về 0: mọi phụ huynh trong đồ thị đã được xử lý.',{enqueued:child})}
  }
  state.processed.push(u);state.current=null;state.edge=null;
  push('REMOVE','Xử lý xong '+u,'Mọi cạnh đi ra của '+u+' đã được xét. Gỡ node này khỏi đồ thị còn lại.',{removedNode:u,enqueued:null});
 }
 push('COMPLETE','Đã xử lý đủ 8 người','Q rỗng và topoOrder có đủ 8 ID. Thu được một thứ tự topo hợp lệ.',{success:true});
 push('TOPO','Đặt lại DAG theo topoOrder','Khôi phục đúng 8 cạnh gốc. Mọi cạnh nối từ ID đứng trước tới ID đứng sau.',{layout:'topo',success:true});
 return events;
}
const data={people,ids,gender,edges,scattered,tracePositions:scattered,topo,family,familyPositions:family,relationLevels,roleLabels,makeTrace};
if(typeof module!=='undefined')module.exports=data;else root.KahnData=data;
})(typeof window==='undefined'?globalThis:window);
