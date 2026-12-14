/* Proposed topo-DP Builder for the presentation; Java/contracts have not been migrated. Label rules remain unchanged. */
(function(root){
'use strict';
const D=typeof module!=='undefined'?require('./kahn-data'):root.KahnData;
const queries={full:{target:'P08',k:4,direction:'ANCESTORS'},near:{target:'P08',k:2,direction:'ANCESTORS'},both:{target:'P05',k:3,direction:'BOTH'},desc:{target:'P01',k:4,direction:'DESCENDANTS'}};
const signed=n=>n>0?'+'+n:String(n),sort=a=>a.sort((x,y)=>Math.abs(x)-Math.abs(y)||x-y);
function buildTrace(mode='full',graph=D){
 const query=typeof mode==='string'?queries[mode]:mode,max=query.k-1,topo=[...(graph.topoOrder||graph.ids)],levels={[query.target]:[0]},selected=new Set(),events=[];
 let current=null,edge=null,schedule=[],scheduleIndex=-1,done=[],passLevels={};
 const push=(type,title,text,extra={})=>events.push(JSON.parse(JSON.stringify({type,title,text,query,max,levels,current,edge,selected:[...selected],schedule,scheduleIndex,done,passLevels,...extra})));
 push('START','Khởi tạo mức 0 cho target','Chỉ target có dữ liệu ban đầu; các tập còn lại rỗng. Giới hạn mỗi hướng là '+max+' cạnh.');
 const directions=query.direction==='BOTH'?['ANCESTORS','DESCENDANTS']:[query.direction];
 for(const direction of directions){
  const ancestor=direction==='ANCESTORS',step=ancestor?1:-1;passLevels={[query.target]:[0]};schedule=ancestor?[...topo].reverse():[...topo];scheduleIndex=-1;done=[];current=null;edge=null;
  const adjacency=Object.fromEntries(topo.map(id=>[id,[]]));for(const e of graph.edges)adjacency[ancestor?e[1]:e[0]].push(e);
  push('DIRECTION',ancestor?'Tổ tiên: quét NGƯỢC topoOrder':'Hậu duệ: quét THUẬN topoOrder',ancestor?'Con được xét trước cha/mẹ: khi đến một người, mọi người con đã truyền xong tập mức.':'Cha/mẹ được xét trước con: khi đến một người, mọi phụ huynh đã truyền xong tập mức.',{direction});
  for(let i=0;i<schedule.length;i++){
   const u=schedule[i];scheduleIndex=i;current=[u,null];edge=null;
   if(!passLevels[u]?.length){done.push(u);push('SKIP',u+': tập mức rỗng','Đã đi tới vị trí này nhưng không có đường đúng hướng từ target; không truyền dữ liệu.',{direction});continue}
   push('VISIT','Xét '+u+' sau các đỉnh cung cấp dữ liệu','Tập mức theo hướng này đã đủ; bây giờ dùng nó để cập nhật các đỉnh tiếp theo.',{direction});
   const usable=passLevels[u].filter(l=>Math.abs(l)<max);
   for(const e of adjacency[u]){
    if(!usable.length)continue;
    const v=ancestor?e[0]:e[1],additions=sort([...new Set(usable.map(l=>l+step))]);edge=e;
    const before=[...(passLevels[v]||[])];
    push('EDGE','Truyền tập mức '+u+' → '+v,'Mỗi mức còn trong giới hạn dịch '+(ancestor?'+1':'−1')+'; cạnh lưu vẫn có chiều cha/mẹ → con.',{direction,next:[v,additions[0]],additions,before,from:u,to:v});
    selected.add(e.join('>'));passLevels[v]=sort([...new Set([...before,...additions])]);levels[v]=sort([...new Set([...(levels[v]||[]),...additions])]);
    push('RECORD','Hợp các mức vào '+v,'Giữ mọi mức khác nhau; mức trùng chỉ lưu một lần. '+v+' chỉ được xử lý sau khi các đỉnh cung cấp dữ liệu đã xong.',{direction,next:[v,additions[0]],additions,before,from:u,to:v,fresh:passLevels[v].length>before.length});
   }
   edge=null;done.push(u);push('SETTLE','Hoàn tất '+u,usable.length?'Đã truyền xong mọi cạnh áp dụng. Chuyển sang ID kế tiếp trong dải thứ tự.':'Đã chạm biên số đời: giữ tập mức, không truyền tiếp.',{direction});
  }
 }
 current=null;edge=null;
 const order=topo.filter(id=>levels[id]),edges=graph.edges.filter(e=>selected.has(e.join('>')));
 push('RESULT','Đã tính xong các tập relationLevels','Lọc người theo topoOrder gốc và các cạnh đã truyền. Sau bước này mới gắn nhãn và chọn tầng hiển thị.',{order,edges});return events;
}
function label(level,gender){
 const male=gender==='MALE',female=gender==='FEMALE',d=Math.abs(level),greatDegree=Math.max(0,d-2);
 let type,vi;
 if(!level){type='SELF';vi='Bản thân'}
 else if(level>0){
  const base=male?'FATHER':female?'MOTHER':'PARENT';
  type=d===1?base:d===2?'GRAND'+base:'GREAT_GRAND'+base;
  vi=d===1?(male?'Bố':female?'Mẹ':'Cha/mẹ'):d===2?(male?'Ông':female?'Bà':'Ông/bà'):d===3?(male?'Cụ ông':female?'Cụ bà':'Cụ'):'Tổ tiên đời '+d;
 }else{
  const base=male?'SON':female?'DAUGHTER':'CHILD';
  type=d===1?base:d===2?'GRAND'+base:'GREAT_GRAND'+base;
  vi=d===1?(male?'Con trai':female?'Con gái':'Con'):d===2?(male?'Cháu trai':female?'Cháu gái':'Cháu'):d===3?(male?'Chắt trai':female?'Chắt gái':'Chắt'):'Hậu duệ đời '+d;
 }
 return{level,type,greatDegree,code:type+(greatDegree?'_'+greatDegree:''),vi};
}
function labelTrace(mode='full'){
 const result=buildTrace(mode).at(-1);
 return result.order.map(id=>({id,levels:result.levels[id],relations:result.levels[id].map(l=>label(l,D.gender[id])).sort((a,b)=>Math.abs(a.level)-Math.abs(b.level)||a.code.localeCompare(b.code)),result}));
}
const api={queries,signed,buildTrace,label,labelTrace};if(typeof module!=='undefined')module.exports=api;else root.FamilyViewData=api;
})(typeof window==='undefined'?globalThis:window);
