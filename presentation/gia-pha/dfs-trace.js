/* Java-aligned search semantics: activePath + activeIndexes, first cycle only. */
(function(root){'use strict';
function makeTrace(data){
 const states=Object.fromEntries(data.ids.map(id=>[id,'UNVISITED'])),activePath=[],activeIndexes={},events=[];let cycle=[];
 function emit(type,node,edge,message,line){events.push({type,node,edge:edge?[...edge]:null,message,line,states:{...states},activePath:[...activePath],activeIndexes:{...activeIndexes},cycle:[...cycle]})}
 emit('INIT',null,null,'Tất cả đỉnh chưa được khám phá. Bắt đầu tại A.',0);
 function search(id){
  states[id]='VISITING';activeIndexes[id]=activePath.length;activePath.push(id);
  emit('ENTER',id,null,'Vào '+id+': VISITING, thêm vào đường đệ quy.',1);
  for(const next of data.adjacency[id]){
   emit('CHECK',id,[id,next],'Xét '+id+' → '+next+': '+next+' là '+states[next]+'.',2);
   if(states[next]==='VISITING'){
    emit('BACK_EDGE',id,[id,next],next+' còn trên đường hiện tại: cạnh '+id+' → '+next+' khép kín một chu trình.',3);
    cycle=activePath.slice(activeIndexes[next]);cycle.push(next);
    emit('CYCLE',id,[id,next],'Lấy đoạn từ '+next+', rồi thêm '+next+' để đóng vòng: '+cycle.join(' → ')+'.',4);
    emit('RETURN',id,[id,next],'search('+id+') trả chu trình; không đánh dấu hoàn tất.',5);return true;
   }
   if(states[next]==='UNVISITED'){
    if(search(next)){emit('RETURN',id,null,'search('+id+') chuyển tiếp chu trình lên lời gọi cha.',5);return true}
   }else emit('SKIP',id,[id,next],next+' đã hoàn tất, không còn trên đường hiện tại. Tiếp tục xét cạnh.',6);
  }
  activePath.pop();delete activeIndexes[id];states[id]='VISITED';
  emit('FINISH',id,null,id+' hết cạnh: chuyển VISITED, rút khỏi đường và quay lui.',7);return false;
 }
 for(const id of data.ids)if(states[id]==='UNVISITED'&&search(id))break;
 emit('RESULT',null,null,cycle.length?'findCycle trả ['+cycle.join(', ')+'].':'Không phát hiện chu trình.',8);
 return events;
}
if(typeof module!=='undefined')module.exports={makeTrace};else root.DFSTrace={makeTrace};
})(typeof window==='undefined'?globalThis:window);
