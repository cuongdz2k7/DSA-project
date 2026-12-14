/* Contract-level BFS on bounded path states. This module does not invoke Java. */
(function(root){'use strict';
const persons=[['P01','MALE'],['P02','FEMALE'],['P03','MALE'],['P04','FEMALE'],['P05','MALE'],['P06','FEMALE']].map(([id,gender])=>({id,gender}));
const fixture={persons,edges:[['P01','P03'],['P02','P03'],['P01','P04'],['P02','P04'],['P03','P05'],['P04','P06'],['P02','P05']]};
const outsideFixture={persons:Array.from({length:10},(_,i)=>({id:'Q'+String(i+1).padStart(2,'0'),gender:i%2===0?'MALE':'FEMALE'})),edges:[['Q01','Q03'],['Q02','Q03'],['Q01','Q05'],['Q02','Q05'],['Q03','Q07'],['Q04','Q07'],['Q05','Q08'],['Q06','Q08'],['Q07','Q09'],['Q08','Q10']],query:{firstPersonId:'Q09',secondPersonId:'Q10'}};
const MAX_GENERATIONS=3,sex={MALE:'Nam',FEMALE:'Nữ',UNKNOWN:'Chưa rõ'},key=p=>p.nodeIds.join('>'),text=p=>'['+p.nodeIds.join(',')+']',clone=o=>JSON.parse(JSON.stringify(o));
function path(s,ids){return{sourceId:s,ancestorId:ids.at(-1),nodeIds:[...ids],edgeCount:ids.length-1}}
function parentsIndex(graph){const out={};for(const [p,c] of graph.edges)(out[c]??=[]).push(p);return out}
function makeTrace(source='P05',graph=fixture,maxGenerations=MAX_GENERATIONS){
 const parents=parentsIndex(graph),initial=path(source,[source]),queue=[initial],ancestorPaths={},created=[initial],processed=[],events=[];let current=null,edge=null,next=null;
 const push=(type,title,message,extra={})=>events.push(clone({type,title,message,source,queue,ancestorPaths,created,processed,current,edge,next,hold:950,...extra}));
 push('START','Bắt đầu từ '+source,'Queue chứa đường chỉ có nguồn; map chưa ghi đường nào.');
 while(queue.length){
  current=queue.shift();edge=null;next=null;push('DEQUEUE','Lấy '+text(current)+' khỏi đầu queue','Đây là một đường tới '+current.ancestorId+'; các đường khác tới cùng người vẫn có thể đang chờ.');
  (ancestorPaths[current.ancestorId]??=[]).push(current);push('RECORD','Ghi đường vào ancestorPaths['+current.ancestorId+']',ancestorPaths[current.ancestorId].length>1?'Bổ sung đường thứ '+ancestorPaths[current.ancestorId].length+' tới cùng ID; giữ cả đường ngắn và đường dài trong biên.':queue.some(p=>p.ancestorId===current.ancestorId)?text(queue.find(p=>p.ancestorId===current.ancestorId))+' vẫn chờ trong queue; map chưa có đủ các đường tới '+current.ancestorId+'.':'Đã ghi đường vừa lấy ra. Đường mới sinh còn nằm trong queue, chưa được ghi vào map.',{hold:1200});
  if(current.edgeCount===maxGenerations-1)push('BOUND','Đã đủ '+(maxGenerations-1)+' cạnh: giữ đường và dừng','Phạm vi '+maxGenerations+' đời tính cả nguồn. Không nối thêm ID sau đường này.',{hold:1300});
  else{
   push('CHECK',current.edgeCount+' cạnh: còn được mở rộng','Đọc danh sách cha/mẹ của '+current.ancestorId+' từ parentsByChild.');
   if(!parents[current.ancestorId]?.length)push('LEAF','Không có cha/mẹ được ghi nhận','Nhánh kết thúc tự nhiên; không tạo người hoặc cạnh để đủ số đời.');
   for(const p of parents[current.ancestorId]||[]){
    edge=[p,current.ancestorId];next=path(source,[...current.nodeIds,p]);push('EDGE','Nối thêm '+p+' vào đường hiện tại','Sao chép tiền tố '+text(current)+', rồi thêm ID cha/mẹ ở cuối.');
    queue.push(next);created.push(next);push('ENQUEUE','Đưa '+text(next)+' vào cuối queue','Nhánh cây mới biểu diễn một đường đang chờ. Map sẽ ghi nó khi được lấy ra xử lý.');
   }
  }
  processed.push(key(current));edge=null;next=null;push('PATH_DONE','Xong đường '+text(current),'Tiếp tục lấy đường ở đầu queue; thứ tự độ dài không giảm.');
 }
 current=null;push('RESULT','Đã duyệt hết các đường từ '+source,Object.values(ancestorPaths).flat().length+' đường đã ghi; cùng endpoint vẫn có thể có nhiều đường.',{hold:1300});return events;
}
function check(graph=fixture,first='P05',second='P06',maxGenerations=MAX_GENERATIONS){
 const a=makeTrace(first,graph,maxGenerations).at(-1).ancestorPaths,b=makeTrace(second,graph,maxGenerations).at(-1).ancestorPaths,commonAncestorIds=Object.keys(a).filter(id=>b[id]).sort(),paths=commonAncestorIds.flatMap(id=>[...a[id],...b[id]]),ids=new Set(paths.flatMap(p=>p.nodeIds)),edges=new Set(paths.flatMap(p=>p.nodeIds.slice(1).map((parent,i)=>parent+'>'+p.nodeIds[i])));
 return{query:{firstPersonId:first,secondPersonId:second},commonAncestorIds,paths,evidencePersons:graph.persons.filter(p=>ids.has(p.id)),evidenceEdges:graph.edges.filter(e=>edges.has(e.join('>'))),related:commonAncestorIds.length>0,firstAncestorPaths:a,secondAncestorPaths:b};
}
const api={fixture,outsideFixture,MAX_GENERATIONS,sex,key,text,path,parentsIndex,makeTrace,check};if(typeof module==='object'&&module.exports)module.exports=api;else root.BFSData=api;
})(typeof window==='object'?window:globalThis);
