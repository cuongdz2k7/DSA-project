/* Executable teaching model of the input contract; does not execute Java. */
(function(root){'use strict';
const gates=[['counts','Số lượng'],['ids','ID không trùng'],['genders','Token giới tính'],['known','ID tham chiếu'],['edges','Cạnh không trùng'],['self','Không self-parent'],['cycle','Không chu trình'],['parents','Giới tính phụ huynh'],['query','Điều kiện query']];
const base=['PERSON_COUNT 3','PERSON P01 MALE "Nam"','PERSON P02 FEMALE "Hoa Nguyễn"','PERSON P03 UNKNOWN','EDGE_COUNT 2','EDGE P01 P03','EDGE P02 P03','QUERY FAMILY_TREE P03 2 ANCESTORS'];
function rawFor(mode){let a=[...base];if(mode==='syntax')a[1]='PERSON P01 MALE "Nam';if(mode==='unknown')a[5]='EDGE P99 P03';if(mode==='gender')a[2]='PERSON P02 MALE "Hoa Nguyễn"';return a}
function makePipeline(mode='valid'){
 const raw=rawFor(mode),events=[],passed=[],persons=[],edges=[];let query;
 const snapshot=(phase,gate,label,detail,value,line=null,error=null,terminal=false)=>{
  if(!error&&gate&&!passed.includes(gate))passed.push(gate);
  events.push({phase,gate,label,detail,value:JSON.parse(JSON.stringify(value??null)),line,error,terminal,passed:[...passed],success:terminal&&!error});
 };
 const fail=(phase,gate,code,detail,line)=>snapshot(phase,gate,'Dừng tại '+gate,detail,{valid:false,data:null,error:{code,detail,cycle:[]}},line,{code,detail,cycle:[]},true);
 snapshot('raw','raw','Nhận raw text','Ví dụ ba người theo tài liệu luồng input. Chọn tình huống để thay đổi đúng một yếu tố.',{lines:raw.length},null);
 snapshot('parse','prepare','Chuẩn bị dòng','Trim từng dòng và bỏ dòng trống; tìm các marker của tài liệu.',{markers:['PERSON_COUNT','EDGE_COUNT','QUERY']},0);
 snapshot('parse','read-count','Đọc PERSON_COUNT','Token count đọc được thành số nguyên; việc khớp số bản ghi thuộc Validate.',{declaredPersonCount:3},0);
 for(let i=1;i<=3;i++){
  const m=raw[i].match(/^PERSON\s+(\S+)\s+(\S+)(?:\s+(?:"([^"]*)"|(\S+)))?$/);
  if(!m||m[4]?.includes('"')){fail('parse','parse','MALFORMED_INPUT','line '+(i+1)+': invalid PERSON record',i);return {raw,events}}
  persons.push({id:m[1],genderToken:m[2],name:m[3]??m[4]??''});
  snapshot('parse','person-'+i,'Đọc bản ghi '+m[1],'Tên giữ nguyên; giới tính vẫn là token chưa được xác nhận.',persons.at(-1),i);
 }
 snapshot('parse','read-edges','Đọc EDGE_COUNT và các cạnh','Mỗi cạnh có parentId và childId. Chưa kiểm tra ID có tồn tại.',{declaredEdgeCount:2},4);
 for(let i=5;i<=6;i++){const a=raw[i].split(/\s+/);edges.push({parentId:a[1],childId:a[2]});snapshot('parse','edge-'+i,'Đọc cạnh '+a[1]+' → '+a[2],'Parse nhận diện đủ ba token của bản ghi EDGE.',edges.at(-1),i)}
 const qa=raw[7].split(/\s+/);query={type:qa[1],arguments:qa.slice(2)};
 snapshot('parse','parse','Parse thành công','QUERY là dòng nội dung cuối; ParsedInput gồm graph và query.',{graph:{declaredPersonCount:3,persons,declaredEdgeCount:2,edges},query},7);
 const ids=new Set(persons.map(p=>p.id)),known=new Set(['MALE','FEMALE','UNKNOWN']);
 const validators=[
  ()=>persons.length!==3||edges.length!==2?['INVALID_COUNT','Số lượng khai báo không khớp']:null,
  ()=>ids.size!==persons.length?['DUPLICATE_ID','ID bị lặp']:null,
  ()=>{const p=persons.find(p=>!known.has(p.genderToken));return p?['INVALID_GENDER',p.genderToken]:null},
  ()=>{for(const e of edges)for(const id of [e.parentId,e.childId])if(!ids.has(id))return ['UNKNOWN_ID',id];for(const id of [query.arguments[0]])if(!ids.has(id))return ['UNKNOWN_ID',id];return null},
  ()=>new Set(edges.map(e=>e.parentId+'>'+e.childId)).size!==edges.length?['DUPLICATE_EDGE','Cạnh bị lặp']:null,
  ()=>{const e=edges.find(e=>e.parentId===e.childId);return e?['SELF_PARENT',e.parentId]:null},
  ()=>{const a=Object.fromEntries([...ids].map(id=>[id,[]]));edges.forEach(e=>a[e.parentId].push(e.childId));const visiting=new Set(),done=new Set();function dfs(id){if(visiting.has(id))return true;if(done.has(id))return false;visiting.add(id);if(a[id].some(dfs))return true;visiting.delete(id);done.add(id);return false}return [...ids].some(dfs)?['DIRECTED_CYCLE','Phát hiện chu trình']:null},
  ()=>{const gender=Object.fromEntries(persons.map(p=>[p.id,p.genderToken])),seen={};for(const e of edges){const g=gender[e.parentId];if(g==='UNKNOWN')continue;const k=e.childId+':'+g;if(seen[k]&&seen[k]!==e.parentId)return ['SAME_GENDER_PARENTS',`child=${e.childId} parents=${seen[k]},${e.parentId} gender=${g}`];seen[k]=e.parentId}return null},
  ()=>{if(!['FAMILY_TREE','CHECK_RELATIONSHIP'].includes(query.type))return ['INVALID_QUERY_TYPE',query.type];if(query.type==='FAMILY_TREE'){if(!/^\d+$/.test(query.arguments[1])||Number(query.arguments[1])<1)return ['INVALID_GENERATION',query.arguments[1]];if(!['ANCESTORS','DESCENDANTS','BOTH'].includes(query.arguments[2]))return ['INVALID_DIRECTION',query.arguments[2]]}return null}
 ];
 const detail=['3 người, 2 cạnh: đúng số lượng khai báo.','P01, P02, P03 là ba định danh khác nhau.','MALE, FEMALE, UNKNOWN đều thuộc tập chấp nhận.','ID của mọi cạnh và target query đều tồn tại.','Hai cặp parentId–childId khác nhau.','Không người nào có cạnh đến chính mình.','Hai cạnh chỉ đi từ P01/P02 đến P03; không có vòng.','Mỗi child không có hai phụ huynh khác ID cùng giới tính đã biết.','FAMILY_TREE: target tồn tại, số đời 2 ≥ 1, hướng ANCESTORS hợp lệ.'];
 for(let i=0;i<gates.length;i++){const [id,label]=gates[i],err=validators[i]();if(err){fail('validate',id,...err,id==='known'?5:id==='parents'?2:null);return {raw,events}}snapshot('validate',id,(i+1)+'. '+label,detail[i],{gate:i+1,status:'PASS'},id==='genders'?2:id==='known'?5:id==='query'?7:null)}
 snapshot('validated','validated','Validate thành công','ValidatedInput đánh dấu dữ liệu đã vượt qua các gate trong pipeline.',{type:'ValidatedInput',persons:3,edges:2},null);
 const model={graph:{persons:persons.map(p=>({id:p.id,gender:p.genderToken,name:p.name})),edges},query:{type:'FamilyTreeQuery',targetId:query.arguments[0],numberOfGenerations:Number(query.arguments[1]),direction:query.arguments[2]}};
 snapshot('normalize','normalize','Chuyển sang model chính thức','Gender/Direction thành enum, số đời thành int; giữ nguyên ID và quan hệ.',model,7);
 snapshot('result','success','Input hợp lệ','ValidationResult.success chứa NormalizedInput. Dữ liệu sẵn sàng cho module thuật toán.',{valid:true,data:model,error:null},null,null,true);
 return {raw,events};
}
const api={gates,base,rawFor,makePipeline};if(typeof module!=='undefined')module.exports=api;else root.InputFlow=api;
})(typeof window==='undefined'?globalThis:window);
