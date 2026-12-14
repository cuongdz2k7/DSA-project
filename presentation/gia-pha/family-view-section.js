(function(){
'use strict';
const D=KahnData,F=FamilyViewData;
function initAll(controllers,H){
 const {scene,register,label,tokens}=H;
 const signed=F.signed,levelsText=levels=>'['+levels.map(signed).join(', ')+']';
 function cases(c){c.r.querySelectorAll('[data-family-case]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.familyCase===c.mode)))}
 function attachCases(c,factory){c.mode='full';c.select=function(mode){FGMotion.cancel();this.abort();this.mode=mode;this.events=factory(mode);this.cursor=0;this.refresh();FGMotion.enrich(this.r,this)};c.r.querySelectorAll('[data-family-case]').forEach(b=>b.onclick=()=>c.select(b.dataset.familyCase));cases(c)}
 let r=document.getElementById('family-pipeline-overview');
 register(r,[{text:'TopoResult chỉ chứa thứ tự toàn graph, chưa biết target nào cần hiển thị.'},{text:'Builder lấy query làm điểm xuất phát và tính relationLevels trước khi tạo graph con.'},{text:'Labeler ánh xạ level và gender; một người có thể giữ nhiều nhãn.'},{text:'Cuối cùng mới chọn tầng và vị trí trên màn hình; kết quả quan hệ không bị thay đổi.'}],(s,c)=>{c.r.querySelectorAll('[data-pipe-stage]').forEach(n=>n.classList.toggle('is-current',Number(n.dataset.pipeStage)===c.cursor));label(c.r,'[data-family-message]',s.text)},(s,c)=>c.pop(c.r.querySelector('[data-pipe-stage="'+c.cursor+'"]>span')),controllers);
 // A structural layout is supplied only to make dependencies readable; it is not the query output.
 function calculationScene(host){const sc=scene(host);host.classList.add('dp-computation-graph');host.querySelectorAll('.kx-levels text').forEach((n,i)=>n.textContent='R'+(i+1));return sc}
 function math(r,sel,tex){const e=r.querySelector(sel);e.removeAttribute('data-math-rendered');e.dataset.math=tex;FGMath.render(e)}
 function strip(host,order,at=-1,done=[]){host.innerHTML=order.map((id,i)=>'<span class="dp-order-token'+(i===at?' is-current':'')+(done.includes(id)?' is-done':'')+'" data-dp-order-id="'+id+'"><small>'+(i+1)+'</small><b>'+id+'</b></span>').join('')}
 function setTex(id,ls,symbol='L'){return symbol+'(\\mathrm{'+id+'})=\\{'+ls.join(',')+'\\}'}
 r=document.getElementById('family-builder-method');const methodScene=calculationScene(r.querySelector('[data-dp-method-scene]'));
 const methodEvents=[
 {phase:0,focus:['P08'],levels:{P08:[0]},tex:'L(\\mathrm{P08})=\\{0\\}'},
 {phase:1,focus:['P08'],edges:['P05>P08','P07>P08'],levels:{P08:[0],P05:[1],P07:[1]},tex:'L(\\mathrm{P05})=\\{1\\},\\quad L(\\mathrm{P07})=\\{1\\}'},
 {phase:2,focus:['P07'],edges:['P05>P07'],levels:{P08:[0],P05:[1,2],P07:[1]},tex:'L(\\mathrm{P05})\\leftarrow\\{1\\}\\cup\\{2\\}=\\{1,2\\}'},
 {phase:3,focus:['P05'],levels:{P08:[0],P05:[1,2],P07:[1]},tex:'D=3,\\quad L(\\mathrm{P05})=\\{1,2\\}'}
 ];
 register(r,methodEvents,(s,c)=>{methodScene.render({layout:'family',focus:s.focus,focusEdges:s.edges||[]});D.ids.forEach(id=>{methodScene.nodes[id].style.opacity=s.levels[id]?'1':'.22';methodScene.nodes[id].querySelector('.kx-node-role').textContent=s.levels[id]?levelsText(s.levels[id]):''});c.r.querySelectorAll('[data-builder-step]').forEach(n=>n.classList.toggle('is-current',Number(n.dataset.builderStep)===s.phase));math(c.r,'[data-dp-method-equation]',s.tex)},(s,c)=>{s.focus.forEach(id=>c.pop(methodScene.nodes[id].querySelector('.kahn-node-visual')));(s.edges||[]).forEach(e=>c.travel(methodScene.paths[e],true))},controllers,methodScene);
 r=document.getElementById('family-dp-order');const orderScene=calculationScene(r.querySelector('[data-dp-order-scene]'));
 register(r,[{phase:0,order:D.ids,edges:['P01>P05','P02>P05'],done:['P01','P02','P03','P04'],text:'P01/P02 đã xong → tới P05'},{phase:1,order:[...D.ids].reverse(),edges:['P05>P07','P05>P08'],done:['P08','P07','P06'],text:'P08/P07 đã xong → tới P05'}],(s,c)=>{orderScene.render({layout:'family',current:'P05',focusEdges:s.edges});s.done.forEach(id=>orderScene.nodes[id].classList.add('is-done'));c.r.querySelectorAll('[data-dp-direction]').forEach(n=>n.classList.toggle('is-current',Number(n.dataset.dpDirection)===s.phase));label(c.r,'[data-dp-order-title]',s.text);label(c.r,'[data-dp-order-caption]',s.phase?'NGƯỢC topoOrder · con trước cha/mẹ':'THUẬN topoOrder · cha/mẹ trước con');strip(c.r.querySelector('[data-dp-order-list]'),s.order,s.order.indexOf('P05'),s.done)},(s,c)=>{s.edges.forEach(e=>c.travel(orderScene.paths[e],!!s.phase));c.pop(orderScene.nodes.P05.querySelector('.kahn-node-visual'))},controllers,orderScene);
 r=document.getElementById('family-builder-trace');const sc=calculationScene(r.querySelector('[data-family-scene]'));
 r.querySelector('[data-family-levels]').innerHTML=D.people.map(p=>'<tr data-level-person="'+p.id+'"><th>'+p.id+' <small>'+({MALE:'Nam',FEMALE:'Nữ',UNKNOWN:'Chưa rõ'}[p.gender])+'</small></th><td></td></tr>').join('');
 const builder=register(r,F.buildTrace(),(s,c)=>{
  cases(c);sc.render({layout:'family',current:s.current?.[0],focus:s.type==='RECORD'?[s.to]:[],edge:s.edge});
  const complete=s.type==='RESULT',schedule=s.schedule.length?s.schedule:[...D.ids].reverse();
  D.ids.forEach(id=>{const chosen=!!s.levels[id],n=sc.nodes[id];n.style.opacity=chosen?'1':'.28';n.querySelector('.kx-node-role').textContent=chosen?levelsText(s.levels[id]):'—';const row=c.r.querySelector('[data-level-person="'+id+'"]');row.querySelector('td').textContent=chosen?levelsText(s.levels[id]):'—';row.classList.toggle('is-current',s.current?.[0]===id);row.classList.toggle('is-chosen',chosen);row.classList.toggle('is-done',s.done.includes(id)&&chosen);n.classList.toggle('is-done',s.done.includes(id)&&chosen)});
  Object.entries(sc.paths).forEach(([id,p])=>p.style.opacity=s.selected.includes(id)||s.edge?.join('>')===id?'1':'.2');
  label(c.r,'[data-family-title]',s.title);label(c.r,'[data-family-text]',s.text);label(c.r,'[data-family-current]',s.current?.[0]||'—');
  label(c.r,'[data-family-schedule-title]',s.direction==='DESCENDANTS'?'THUẬN topoOrder ↓':'NGƯỢC topoOrder ↑');strip(c.r.querySelector('[data-family-schedule]'),schedule,s.scheduleIndex,s.done);
  const symbol=s.query.direction==='BOTH'?(s.direction==='DESCENDANTS'?'L_{\\downarrow}':'L_{\\uparrow}'):'L';
  const tex=s.additions?symbol+'(\\mathrm{'+s.to+'})\\leftarrow\\{'+s.before.join(',')+'\\}\\cup\\{'+s.additions.join(',')+'\\}':s.current?setTex(s.current[0],s.passLevels[s.current[0]]||[],symbol):'L(\\mathrm{'+s.query.target+'})=\\{0\\},\\quad D='+s.max;
  math(c.r,'[data-family-transfer]',tex);
  label(c.r,'[data-family-output]',complete?s.order.length+' người · '+s.edges.length+' cạnh được chọn; chuyển sang gắn nhãn.':s.query.direction==='BOTH'?'Bảng đang giữ hợp kết quả hai lượt.':'Mức khác nhau vẫn được giữ.');
  c.r.dataset.familyPhase=s.type;
 },(s,c)=>{if(s.type==='VISIT')c.pop(sc.nodes[s.current[0]].querySelector('.kahn-node-visual'));if(s.type==='EDGE')c.travel(sc.paths[s.edge.join('>')],s.direction==='ANCESTORS');if(s.type==='RECORD')c.pop(sc.nodes[s.to].querySelector('.kahn-node-visual'))},controllers,sc);
 attachCases(builder,F.buildTrace);
 r=document.getElementById('family-label-rules');
 register(r,[0,1,2,3,4,5,6].map(phase=>({phase})),(s,c)=>c.r.querySelectorAll('[data-label-rule]').forEach(n=>n.classList.toggle('is-current',Number(n.dataset.labelRule)===s.phase)),null,controllers);
 r=document.getElementById('kahn-family-tree');const fam=scene(r.querySelector('[data-scene]'));
 register(r,[{layout:'topo',roles:'levels',title:'Đọc đủ mức đã tính, trước khi chọn tầng'},{layout:'topo',roles:'labels',title:'Giữ đủ nhãn của từng người'},{layout:'family',roles:'labels',title:'Chuyển sang tầng theo mức xa target nhất',hold:1900},{layout:'family',roles:'labels',focus:['P05'],focusEdges:['P05>P08'],title:'P05 chỉ ở +2, vẫn giữ Bố, Ông và cạnh trực tiếp'}],(s,c)=>{fam.render(s);label(c.r,'[data-scene-title]',s.title)},(s,c,p)=>{if(s.layout!==p.layout)c.morph(fam,p.layout,s.layout);else c.pop(fam.nodes.P05.querySelector('.kahn-node-visual'))},controllers,fam);
}
window.FAMILY_SECTION={initAll};
})();
