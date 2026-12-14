(function(){
'use strict';
const D=DFSData;
function graph(host,ids,edges,pos,view='0 0 950 535'){
 const marker='df-arrow-'+host.dataset.dfGraphId;
 const path=e=>{const [x,y]=pos[e[0]],[xx,yy]=pos[e[1]],dx=xx-x,dy=yy-y,t=Math.min(dx?55/Math.abs(dx):Infinity,dy?38/Math.abs(dy):Infinity);return 'M'+(x+dx*t)+' '+(y+dy*t)+' L'+(xx-dx*t)+' '+(yy-dy*t)};
 host.innerHTML='<svg class="df-svg" viewBox="'+view+'" role="img" aria-label="Đồ thị minh họa DFS"><defs><marker id="'+marker+'" markerWidth="18" markerHeight="16" refX="16" refY="8" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 L17 8 L0 16Z" fill="context-stroke"/></marker></defs>'+edges.map(e=>'<path class="df-edge" data-df-edge="'+e.join('>')+'" d="'+path(e)+'" marker-end="url(#'+marker+')"/>').join('')+ids.map(id=>'<g class="df-node" data-df-node="'+id+'" transform="translate('+pos[id].join(' ')+')"><g class="df-node-visual"><rect x="-55" y="-38" width="110" height="76" rx="17"/><text class="df-node-id" y="-6">'+id+'</text><text class="df-node-gender" y="21">UNKNOWN</text></g></g>').join('')+'</svg>';
 const nodes=Object.fromEntries([...host.querySelectorAll('[data-df-node]')].map(n=>[n.dataset.dfNode,n])),paths=Object.fromEntries([...host.querySelectorAll('[data-df-edge]')].map(n=>[n.dataset.dfEdge,n]));
 function render(states={},current=null,edge=null,cycle=[]){Object.entries(nodes).forEach(([id,n])=>{n.setAttribute('class','df-node '+(states[id]||'UNVISITED')+(id===current?' is-current':'')+(cycle.includes(id)?' is-cycle':''))});Object.entries(paths).forEach(([id,p])=>{p.classList.toggle('is-current',id===edge?.join('>'));p.classList.toggle('is-cycle',cycle.slice(1).some((b,i)=>cycle[i]+'>'+b===id))})}
 return{nodes,paths,render};
}
function initAll(controllers,H){
 const {register,label}=H,stack=(r,sel,ids)=>{r.querySelector(sel).innerHTML=ids.length?ids.map(id=>'<span class="df-chip">'+id+'</span>').join(''):'<em>∅</em>'};
 let r=document.getElementById('dfs-cycle-witness');
 const host=r.querySelector('[data-df-witness-graph]');host.dataset.dfGraphId='witness';
 const wp={A:[110,80],D:[380,80],F:[760,80],G:[760,330]},we=[['A','D'],['D','F'],['F','G'],['G','D']],wg=graph(host,Object.keys(wp),we,wp,'0 0 950 430');
 const witness=[
 {step:0,work:['A','D','F','G'],out:[],title:'Đường đang hoạt động'},
 {step:0,work:['A','D','F','G'],out:[],title:'G → D khép vòng',edge:['G','D']},
 {step:1,work:['A','D','F'],out:['G'],title:'Pop G từ bản sao'},
 {step:1,work:['A','D'],out:['G','F'],title:'Pop F từ bản sao'},
 {step:1,work:['A'],out:['G','F','D'],title:'Pop D rồi dừng trước A'},
 {step:2,work:['A'],out:['D','F','G'],title:'Đảo lại thứ tự'},
 {step:2,work:['A'],out:['D','F','G','D'],title:'Thêm D để đóng chu trình',cycle:['D','F','G','D']},
 {step:2,work:['A'],out:['D','F','G','D'],title:'Chu trình đã khép kín',cycle:['D','F','G','D'],returned:true}
 ];
 register(r,witness,(s,c)=>{const last=c.r.querySelector('[data-df-copy-stack] .df-chip:last-child');c.popRect=last?.getBoundingClientRect();wg.render({A:'VISITING',D:'VISITING',F:'VISITING',G:'VISITING'},'G',s.edge,s.cycle||[]);stack(c.r,'[data-df-copy-stack]',s.work);label(c.r,'[data-df-tray-title]',s.title);label(c.r,'[data-df-witness-output]','['+s.out.join(', ')+']');c.r.querySelector('[data-df-return]').classList.toggle('is-visible',!!s.returned);label(c.r,'[data-df-return-value]',s.returned?'['+s.out.join(', ')+']':'');c.r.querySelectorAll('[data-df-step]').forEach(n=>n.classList.toggle('is-current',Number(n.dataset.dfStep)===s.step))},(s,c,p)=>{
  c.pop(c.r.querySelector('[data-df-witness-output]'));
  if(s.edge){c.draw(wg.paths[s.edge.join('>')]);c.travel(wg.paths[s.edge.join('>')])}
  if(s.work.length<p.work.length&&c.popRect){const b=c.popRect,chip=document.createElement('span');chip.className='df-pop-flight';chip.textContent=p.work.at(-1);chip.style.left=b.x+'px';chip.style.top=b.y+'px';document.body.append(chip);c.flights.add(chip);const a=c.fx(chip,[{opacity:1,transform:'translate(0,0) scale(1)'},{opacity:0,transform:'translate(70px,-40px) scale(1.18)'}],{duration:550});a?.finished.then(()=>{chip.remove();c.flights.delete(chip)},()=>{chip.remove();c.flights.delete(chip)})}
  if(s.cycle&&!p.cycle)s.cycle.slice(1).forEach((b,i)=>c.draw(wg.paths[s.cycle[i]+'>'+b],i*120));
  if(s.returned){const source=c.r.querySelector('[data-df-witness-output]'),target=c.r.querySelector('[data-df-return-value]');c.fly(source.getBoundingClientRect(),target,'[D, F, G, D]');c.fx(target,[{opacity:0,transform:'scale(.9)'},{opacity:0,transform:'scale(.9)',offset:.65},{opacity:1,transform:'scale(1)'}],{duration:750*c.speed});}
 },controllers);
 r=document.getElementById('dfs-complexity');
 const messages=['Tiền xử lý đọc mỗi người và cạnh một lần.','VISITED ngăn mở lại một lời gọi DFS cho đỉnh đã hoàn tất.','Một đỉnh có thể nhận nhiều cạnh đi vào, nhưng mỗi cạnh vẫn là một mục riêng và chỉ được xét một lần.','Tổng thời gian tuyến tính theo số đỉnh và số cạnh.'];
 register(r,messages.map((text,phase)=>({text,phase})),(s,c)=>{c.r.querySelectorAll('[data-df-cost]').forEach(n=>n.classList.toggle('is-current',Number(n.dataset.dfCost)===s.phase));c.r.querySelector('.df-cost-sum').classList.toggle('is-complete',s.phase===3);label(c.r,'[data-df-cost-message]',s.text)},null,controllers);
}
window.DFSLessons={initAll};
})();
