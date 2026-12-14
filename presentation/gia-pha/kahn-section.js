/* One motion owner per lesson. Semantic events drive graph, tables and prose. */
(function(){
'use strict';
const D=KahnData,NS='http://www.w3.org/2000/svg',reduced=matchMedia('(prefers-reduced-motion: reduce)');
const sex={MALE:'Nam',FEMALE:'Nữ',UNKNOWN:'Chưa rõ'},esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let serial=0;
function edgePath(edge,positions,layout){
 const [a,b]=edge,id=a+'>'+b,[x,y]=positions[a],[xx,yy]=positions[b];
 if(layout==='scattered'){
 const fixed={'P01>P05':'M215 110 C330 140 410 230 435 280','P02>P05':'M975 140 C820 170 730 260 585 280','P03>P06':'M265 560 C180 540 150 500 130 447','P04>P06':'M720 137 C760 240 800 360 650 365 L300 365 Q240 365 205 400','P05>P07':'M585 280 C800 280 960 340 1030 418','P06>P07':'M205 400 C470 435 720 430 955 465','P05>P08':'M510 327 C510 410 620 450 650 508','P07>P08':'M1030 512 C1000 610 850 620 725 555'};
 return fixed[id];
 }
 if(layout==='topo'){
 const gap=D.ids.indexOf(b)-D.ids.indexOf(a),above=D.edges.findIndex(e=>e[0]===a&&e[1]===b)%2===0;
 const start=y+(above?-47:47),height=80+gap*29,control=start+(above?-height:height);
 return 'M'+x+' '+start+' C'+(x+30)+' '+control+' '+(xx-30)+' '+control+' '+xx+' '+start;
 }
 if(layout==='family'&&id==='P05>P08')return 'M345 255 C160 370 305 590 665 600';
 const dx=xx-x,dy=yy-y,t=Math.min(dx?75/Math.abs(dx):Infinity,dy?47/Math.abs(dy):Infinity);
 return 'M'+(x+dx*t)+' '+(y+dy*t)+' L'+(xx-dx*t)+' '+(yy-dy*t);
}
function scene(host){
 const marker='kx-arrow-'+(++serial);
 host.innerHTML='<svg class="kx-svg" viewBox="0 0 1280 660" role="img" aria-label="Tám người và tám cạnh cha mẹ đến con"><defs><marker id="'+marker+'" markerWidth="17" markerHeight="15" refX="16" refY="7.5" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L17 7.5 L0 15Z" fill="context-stroke"/></marker></defs><g class="kx-levels">'+[15,190,365,540].map((y,i)=>'<rect x="180" y="'+y+'" width="1000" height="'+(i===3?112:128)+'" rx="22"/><text x="90" y="'+(y+73)+'">'+[ '+3','+2','+1','0'][i]+'</text>').join('')+'</g><g class="kx-scene-edges">'+D.edges.map(e=>'<path class="kx-edge" data-kahn-edge="'+e.join('>')+'" marker-end="url(#'+marker+')"/>').join('')+'</g><g class="kx-scene-nodes">'+D.people.map(p=>'<g class="kx-person" data-kahn-node="'+p.id+'" data-gender="'+p.gender+'"><title>'+p.id+' · '+sex[p.gender]+'</title><g class="kahn-node-visual"><rect x="-75" y="-47" width="150" height="94" rx="17"/><text class="kx-node-id" y="-13">'+p.id+'</text><text class="kx-node-gender" y="13">'+sex[p.gender]+'</text><text class="kx-node-role" y="36"></text></g><text class="kx-node-rank" y="81"></text></g>').join('')+'</g></svg>';
 const svg=host.querySelector('svg'),nodes=Object.fromEntries([...host.querySelectorAll('[data-kahn-node]')].map(n=>[n.dataset.kahnNode,n])),paths=Object.fromEntries([...host.querySelectorAll('[data-kahn-edge]')].map(n=>[n.dataset.kahnEdge,n]));
 let layout='scattered';
 function position(map,style){Object.entries(nodes).forEach(([id,n])=>n.setAttribute('transform','translate('+map[id].join(' ')+')'));D.edges.forEach(e=>paths[e.join('>')].setAttribute('d',edgePath(e,map,style)))}
 function render(s={}){
  layout=s.layout||'scattered';position(D[layout],layout);host.dataset.layout=layout;
  host.querySelector('.kx-levels').style.opacity=layout==='family'?'1':'0';
  const processed=s.processed||[],removed=s.removedEdges||[],restored=layout!=='scattered';
  Object.entries(nodes).forEach(([id,n])=>{
   n.style.opacity=!restored&&processed.includes(id)?'0':'1';
   const box=n.querySelector('rect');box.setAttribute('x',layout==='topo'?'-68':'-75');box.setAttribute('width',layout==='topo'?'136':'150');
   n.classList.toggle('is-current',s.current===id);n.classList.toggle('is-queued',(s.queue||[]).includes(id));n.classList.toggle('is-done',restored&&s.success===true);
   n.classList.toggle('is-focus',(s.focus||[]).includes(id));
   n.querySelector('.kx-node-role').textContent=s.roles==='labels'?D.roleLabels[id].join(' · '):s.roles==='levels'?D.relationLevels[id].map(v=>'+'+v).join(', '):'';
   n.querySelector('.kx-node-rank').textContent='';
  });
  Object.entries(paths).forEach(([id,p])=>{p.style.opacity=!restored&&removed.includes(id)?'0':'1';p.classList.toggle('is-active',s.edge?.join('>')===id||(s.focusEdges||[]).includes(id));p.classList.toggle('is-shortcut',layout==='family'&&id==='P05>P08')});
 }
 return {host,svg,nodes,paths,render,position,get layout(){return layout}};
}
function tokens(host,ids,gender=false,focus=[]){
 if(!host)return;host.innerHTML=ids.length?ids.map(id=>'<span class="kx-token'+(focus.includes(id)?' is-focus':'')+'" data-id="'+id+'"><b>'+id+'</b>'+(gender?'<small>'+sex[D.gender[id]]+'</small>':'')+'</span>').join(''):'<span class="kx-empty">∅</span>';
}
function label(r,selector,text){const e=r.querySelector(selector);if(e)e.textContent=text}
class Lesson{
 constructor(r,events,render,effect,map){
  this.r=r;this.events=events;this.cursor=0;this.renderContent=render;this.effectContent=effect;this.map=map;this.stepControls=true;this.managedPlayback=true;this.running=false;this.paused=false;this.looping=false;this.animations=new Set();this.flights=new Set();this.playEpoch=0;this.fxEpoch=0;this.celebrated=false;
  this.controls=r.querySelector('.v2-controls');
  this.controls.querySelectorAll('[data-v2-action]').forEach(b=>b.onclick=()=>{const a=b.dataset.v2Action;if(a==='play'){this.togglePlay();return}FGMotion.cancel();if(a==='reset'){this.reset();this.intro()}else this.set(this.cursor+(a==='next'?1:-1),true)});
  this.refresh();
 }
 get state(){return this.events[this.cursor]}
 get speed(){return Number(this.controls.querySelector('[data-v2-speed]').value||950)/950}
 sync(){
  this.controls.querySelector('[data-v2-action="prev"]').disabled=this.cursor===0;
  this.controls.querySelector('[data-v2-action="next"]').disabled=this.cursor===this.events.length-1;
  const b=this.controls.querySelector('[data-v2-action="play"]');b.textContent=this.running?'Ⅱ Dừng':this.paused?'▶ Tiếp tục':'▶ Phát';b.setAttribute('aria-pressed',String(this.running));
  this.controls.querySelector('output').textContent=(this.cursor+1)+' / '+this.events.length;
 }
 refresh(){this.renderContent(this.state,this);FGMath.render(this.r);this.sync()}
 clearEffects(){
  this.fxEpoch++;this.animations.forEach(a=>a.cancel());this.animations.clear();this.flights.forEach(n=>n.remove());this.flights.clear();this.r.querySelectorAll('.kx-dot,.v2-fx').forEach(n=>n.remove());this.confetti?.stop();this.confetti=null;clearTimeout(this.confettiTimer);
 }
 abort(){this.playEpoch++;this.looping=false;this.running=false;this.paused=false;this.clearEffects();this.refresh()}
 leave(){this.abort()}
 reset(){this.abort();this.cursor=0;this.celebrated=false;this.refresh()}
 finish(){this.abort();this.cursor=this.events.length-1;this.refresh()}
 set(i,moving=true){
  const before=this.cursor,previous=this.state,oldCards=FGMotion.captureCards(this.r);
  const source=this.r.querySelector('[data-trace-queue] [data-id="'+this.events[Math.max(0,Math.min(this.events.length-1,i))].current+'"]')?.getBoundingClientRect();
  this.clearEffects();this.cursor=Math.max(0,Math.min(this.events.length-1,i));this.refresh();
  if(moving&&this.cursor>before){this.effectContent?.(this.state,this,previous,source);if(!this.r.classList.contains('bf-slide'))FGMotion.enrich(this.r,this,oldCards)}
 }
 fx(el,frames,options={}){
  if(!el||reduced.matches||!this.r.classList.contains('is-active'))return null;
  const a=el.animate(frames,{duration:500*this.speed,easing:'cubic-bezier(.2,.8,.25,1)',fill:'both',...options});this.animations.add(a);if(this.paused)a.pause();
  a.finished.then(()=>{this.animations.delete(a);a.cancel()},()=>this.animations.delete(a));return a;
 }
 tween(ms,fn,done){
  const epoch=this.fxEpoch;let elapsed=0,last=performance.now();fn(0);
  const tick=now=>{if(epoch!==this.fxEpoch)return;const dt=now-last;last=now;if(!this.paused)elapsed+=dt;const t=Math.min(1,elapsed/ms);fn(t);if(t<1)requestAnimationFrame(tick);else done?.()};
  requestAnimationFrame(tick);
 }
 wait(ms,epoch){return new Promise(resolve=>{let elapsed=0,last=performance.now();const tick=now=>{if(epoch!==this.playEpoch){resolve(false);return}const dt=now-last;last=now;if(!this.paused)elapsed+=dt;if(elapsed>=ms){resolve(true);return}requestAnimationFrame(tick)};requestAnimationFrame(tick)})}
 morph(sc,from,to){
  if(reduced.matches)return;const A=D[from],B=D[to],duration=1550*this.speed;
  // Fold the cards before relocation: moving labels cannot cover another person.
  Object.values(sc.nodes).forEach(n=>{
   this.fx(n.querySelector('.kahn-node-visual'),[{transform:'scale(1)'},{transform:'scale(.20)',offset:.16},{transform:'scale(.20)',offset:.78},{transform:'scale(1)'}],{duration,easing:'linear'});
   const rect=n.querySelector('rect'),style=getComputedStyle(rect),fill=style.fill,stroke=style.stroke;
   this.fx(rect,[{fill},{fill:stroke,offset:.16},{fill:stroke,offset:.78},{fill}],{duration,easing:'linear'});
   n.querySelectorAll('text').forEach(text=>this.fx(text,[{opacity:1},{opacity:0,offset:.12},{opacity:0,offset:.8},{opacity:1}],{duration,easing:'linear'}));
  });
  Object.values(sc.paths).forEach(path=>this.fx(path,[{opacity:1},{opacity:0,offset:.12},{opacity:0,offset:.8},{opacity:1}],{duration,easing:'linear'}));
  this.fx(sc.host.querySelector('.kx-levels'),[{opacity:0},{opacity:0,offset:.8},{opacity:to==='family'?1:0}],{duration,easing:'linear'});
  this.tween(duration,t=>{const u=Math.max(0,Math.min(1,(t-.16)/.62)),ease=u*u*(3-2*u),map=Object.fromEntries(D.ids.map(id=>[id,A[id].map((v,i)=>v+(B[id][i]-v)*ease)]));sc.position(map,t===1?to:'morph')},()=>sc.position(B,to));
 }
 pop(el){this.fx(el,FGMotion.popFrames(.86),{duration:550*this.speed})}
 draw(path,delay=0,reverse=false){
  if(!path||reduced.matches)return;const length=path.getTotalLength();
  this.fx(path,[{strokeDasharray:length+' '+length,strokeDashoffset:reverse?-length:length},{strokeDasharray:length+' '+length,strokeDashoffset:0}],{duration:660*this.speed,delay:delay*this.speed});
 }
 travel(path,reverse=false){
  if(!path||reduced.matches)return;if(!path.getAnimations().some(a=>a.effect.getKeyframes().some(f=>'strokeDashoffset'in f)))this.draw(path,0,reverse);const dot=document.createElementNS(NS,'circle');dot.setAttribute('class','kx-dot');dot.setAttribute('r','7');path.ownerSVGElement.append(dot);
  const length=path.getTotalLength();this.tween(650*this.speed,t=>{const p=path.getPointAtLength(length*(reverse?1-t:t));dot.setAttribute('cx',p.x);dot.setAttribute('cy',p.y)},()=>dot.remove());
 }
 fly(rect,target,id){
  if(!rect||!target||reduced.matches)return;const b=target.getBoundingClientRect(),n=document.createElement('span');n.className='kx-flight';n.textContent=id;n.style.left=(rect.x+rect.width/2)+'px';n.style.top=(rect.y+rect.height/2)+'px';document.body.append(n);this.flights.add(n);
  const a=this.fx(n,[{transform:'translate(-50%,-50%) scale(.9)',opacity:.8},{transform:'translate(calc(-50% + '+(b.x+b.width/2-rect.x-rect.width/2)+'px),calc(-50% + '+(b.y+b.height/2-rect.y-rect.height/2)+'px)) scale(1)',opacity:0}],{duration:650*this.speed});
  a?.finished.then(()=>{n.remove();this.flights.delete(n)},()=>{n.remove();this.flights.delete(n)});
 }
 celebrate(){
  if(this.celebrated||reduced.matches)return;this.celebrated=true;
  const h=document.createElement('div');h.className='v2-fx';h.setAttribute('aria-hidden','true');this.r.append(h);this.confetti=HPX['confetti-cannon'](h);this.confettiTimer=setTimeout(()=>{this.confetti?.stop();this.confetti=null;h.remove()},1450);
 }
 intro(){
  if(reduced.matches)return;
  this.r.querySelectorAll('.xw-topbar,h2,.kx-lead,.kx-definition').forEach((e,i)=>this.fx(e,FGMotion.popFrames(),{delay:i*95,duration:600}));
  this.r.querySelectorAll('.kahn-node-visual').forEach((n,i)=>this.fx(n,FGMotion.popFrames(.86),{delay:180+i*45,duration:550}));
  FGMotion.enrich(this.r,this);
 }
 enter(){this.refresh();this.intro()}
 togglePlay(){
  if(this.running){this.running=false;this.paused=true;this.animations.forEach(a=>a.pause());FGMotion.setPlayback(false,'Đã tạm dừng');this.sync();return}
  if(this.paused){this.running=true;this.paused=false;this.animations.forEach(a=>{if(a.playState==='paused')a.play()});FGMotion.setPlayback(true);this.sync();return}
  if(this.cursor===this.events.length-1)this.reset();
  this.running=true;this.looping=true;this.paused=false;const epoch=++this.playEpoch;FGMotion.setPlayback(true);this.sync();
  (async()=>{while(true){const hold=({EDGE:900,UPDATE:650,ENQUEUE:700,REMOVE:650,TAKE:850,TOPO:1800}[this.state.type]||this.state.hold||1500)*this.speed;if(!await this.wait(hold,epoch))return;if(this.cursor===this.events.length-1)break;this.set(this.cursor+1,true)}if(epoch===this.playEpoch){this.looping=false;this.running=false;this.sync();FGMotion.setPlayback(false,'Minh họa hoàn tất')}})();
 }
}
function miniGraph(host,parents=['P01','P02']){
 host.innerHTML='<svg viewBox="0 0 900 420" class="kx-mini-svg"><defs><marker id="mini-'+(++serial)+'" markerWidth="16" markerHeight="14" refX="15" refY="7" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 L16 7 L0 14Z" fill="context-stroke"/></marker></defs>'+parents.map((id,i)=>'<path class="kx-mini-edge" data-mini-edge="'+id+'" d="M'+(parents.length===1?270:230+i*440)+' 145 L450 281" marker-end="url(#mini-'+serial+')"/>').join('')+parents.concat(['P05']).map((id,i)=>{const x=i===parents.length?450:parents.length===1?270:230+i*440,y=i===parents.length?330:98;return '<g data-mini-node="'+id+'" transform="translate('+x+' '+y+')" class="kx-person"><g class="kahn-node-visual"><rect x="-85" y="-47" width="170" height="94" rx="18"/><text class="kx-node-id" y="-7">'+id+'</text><text class="kx-node-gender" y="23">'+sex[D.gender[id]]+'</text></g></g>'}).join('')+'</svg>';
}
function register(r,events,render,effect,controllers,map){const c=new Lesson(r,events,render,effect,map);controllers.set(r.id,c);FGMotion.register(r.id,c);return c}
function initAll(controllers){
 let r=document.getElementById('kahn-motivation'),sc=scene(r.querySelector('[data-scene]'));
 register(r,[{layout:'scattered',title:'Bố trí ban đầu · quan hệ đúng, hướng đọc khó theo',text:'Muốn biết ai ở trên ai, ta phải lần theo các mũi tên giữa những node nằm rải rác.'},{layout:'scattered',focusEdges:['P01>P05','P05>P07','P07>P08'],focus:['P01','P05','P07','P08'],title:'Theo một nhánh qua ba thế hệ',text:'P01 → P05 → P07 → P08. Khoảng cách trên màn hình hiện tại không biểu thị số đời.'},{layout:'family',roles:'labels',hold:1800,title:'Đích hiển thị · tầng quan hệ so với P08',text:'Cùng tám người và tám cạnh. P05 ở tầng ông nhưng vẫn giữ cả quan hệ bố trực tiếp với P08.'}],
 (s,c)=>{sc.render(s);label(c.r,'[data-scene-title]',s.title);label(c.r,'[data-narrative]',s.text)},(s,c,p)=>{if(s.layout!==p.layout)c.morph(sc,p.layout,s.layout);else s.focusEdges?.forEach(e=>c.travel(sc.paths[e]))},controllers,sc);
 r=document.getElementById('topo-definition');const defScene=scene(r.querySelector('[data-scene]'));
 const first=D.ids.slice(),other=['P02','P01','P03','P04','P05','P06','P07','P08'];
 register(r,[{order:first,title:'P02 phải đứng trước P05',text:'Cạnh P02 → P05 là một ràng buộc. Trong danh sách bên dưới, vị trí của P02 ở trước P05.'},{order:other,title:'Đổi chỗ hai người độc lập vẫn đúng',text:'P01 và P02 không bắt buộc đứng trước nhau. Đổi chỗ hai ID vẫn giữ tất cả cha mẹ trước con.'},{order:first,title:'Một thứ tự cho các bước xử lý tiếp theo',text:'Project dùng topoOrder để duyệt người theo ràng buộc cha mẹ trước con. Hàng thế hệ được quyết định sau đó bằng mức quan hệ.'}],
 (s,c)=>{defScene.render({layout:'scattered',focusEdges:['P02>P05'],focus:['P02','P05']});tokens(c.r.querySelector('[data-definition-order]'),s.order,true,['P02','P05']);label(c.r,'[data-scene-title]',s.title);label(c.r,'[data-narrative]',s.text)},(s,c)=>{c.travel(defScene.paths['P02>P05']);c.r.querySelectorAll('[data-definition-order] .is-focus').forEach(n=>c.pop(n))},controllers);
 r=document.getElementById('kahn-preparation');miniGraph(r.querySelector('[data-prep-graph]'));
 register(r,[{degree:2,removed:[],queue:['P01','P02','P03','P04'],title:'P05 còn hai cạnh đi vào',text:'P05 phải chờ cả P01 và P02. Ban đầu chỉ P01–P04 có indeg 0.'},{degree:1,removed:['P01'],queue:['P02','P03','P04'],title:'Xử lý P01: còn một cạnh',text:'Cạnh từ P01 đã được gỡ. P05 còn chờ P02 nên chưa được vào Q.'},{degree:0,removed:['P01','P02'],queue:['P03','P04','P05'],title:'Xử lý P02: P05 đã sẵn sàng',text:'indeg của P05 vừa về 0. Đưa P05 vào cuối Q, sau P03 và P04.'}],
 (s,c)=>{label(c.r,'[data-prep-degree]',s.degree);label(c.r,'[data-scene-title]',s.title);label(c.r,'[data-narrative]',s.text);tokens(c.r.querySelector('[data-prep-queue]'),s.queue,true,s.degree===0?['P05']:[]);label(c.r,'[data-prep-queue-note]',s.degree===2?'Khởi tạo theo thứ tự input':'Queue sau khi xử lý phụ huynh');c.r.querySelectorAll('[data-mini-edge]').forEach(e=>{e.style.opacity=s.removed.includes(e.dataset.miniEdge)?'.12':'1'});c.r.querySelector('[data-mini-node="P05"]').classList.toggle('is-queued',s.degree===0)},(s,c)=>{c.pop(c.r.querySelector('[data-prep-degree]'));c.pop(c.r.querySelector('[data-mini-node="P05"] .kahn-node-visual'))},controllers);
 r=document.getElementById('kahn-explainer');miniGraph(r.querySelector('[data-loop-graph]'),['P02']);
 register(r,[
 {title:'Lấy P02 khỏi Q',text:'P02 có indeg 0. Thêm P02 sau P01 trong topoOrder.',queue:['P03','P04'],order:['P01','P02'],degree:1},
 {title:'Theo cạnh P02 → P05',text:'Cạnh này đóng góp 1 vào số đếm còn lại của P05.',queue:['P03','P04'],order:['P01','P02'],degree:1},
 {title:'Giảm 1 → 0 và thêm P05',text:'P05 không còn cạnh đi vào. Thêm P05 sau P04 trong Q.',queue:['P03','P04','P05'],order:['P01','P02'],degree:0},
 {title:'Gỡ P02, tiếp tục với P03',text:'Đã xét hết cạnh đi ra của P02. Lượt tiếp theo lấy người đầu Q.',queue:['P03','P04','P05'],order:['P01','P02'],degree:0}
 ],(s,c)=>{c.r.querySelectorAll('[data-lesson-step]').forEach(n=>n.classList.toggle('is-current',Number(n.dataset.lessonStep)===c.cursor));label(c.r,'[data-scene-title]',s.title);label(c.r,'[data-narrative]',s.text);label(c.r,'[data-loop-queue]','['+s.queue.join(', ')+']');label(c.r,'[data-loop-order]','['+s.order.join(', ')+']');c.r.querySelector('[data-mini-edge]').style.opacity=c.cursor>=2?'.12':'1';c.r.querySelector('[data-mini-node="P02"]').style.opacity=c.cursor===3?'.12':'1';const n=c.r.querySelector('[data-mini-node="P05"]');n.classList.toggle('is-queued',s.degree===0);let text=n.querySelector('.kx-degree-text');if(!text){text=document.createElementNS(NS,'text');text.setAttribute('class','kx-degree-text');text.setAttribute('x','125');text.setAttribute('y','7');n.append(text)}text.textContent='indeg: '+s.degree;},(s,c)=>{c.pop(c.r.querySelector('[data-lesson-step="'+c.cursor+'"] .kx-step-icon'));if(c.cursor===1)c.travel(c.r.querySelector('[data-mini-edge]'))},controllers);
 r=document.getElementById('kahn-trace');const traceScene=scene(r.querySelector('[data-scene]'));
 r.querySelector('[data-trace-indeg]').innerHTML=D.people.map(p=>'<tr data-indeg-person="'+p.id+'"><th>'+p.id+'<small>'+sex[p.gender]+'</small></th><td class="kx-value"></td><td class="kx-status"></td></tr>').join('');
 register(r,D.makeTrace(),(s,c)=>{
  traceScene.render(s);label(c.r,'[data-scene-title]',s.label);label(c.r,'[data-narrative]',s.message);label(c.r,'[data-event-index]',String(c.cursor+1).padStart(2,'0'));label(c.r,'[data-event-badge]',s.layout==='topo'?'DAG theo topoOrder':s.processed.length+' / 8 đã xử lý');
  tokens(c.r.querySelector('[data-trace-queue]'),s.queue,true,s.enqueued?[s.enqueued]:[]);
  tokens(c.r.querySelector('[data-trace-order]'),s.topoOrder,false,s.current?[s.current]:[]);
  c.r.querySelector('.kx-order-band.result').classList.toggle('is-complete',s.success);
  D.ids.forEach(id=>{const row=c.r.querySelector('[data-indeg-person="'+id+'"]');row.querySelector('.kx-value').textContent=s.indeg[id];row.querySelector('.kx-status').textContent=s.processed.includes(id)?'Đã xử lý':s.current===id?'Đang xét':s.queue.includes(id)?'Trong Q':'Đang chờ';row.className=s.processed.includes(id)?'is-done':s.current===id?'is-current':s.queue.includes(id)?'is-queued':'';if(s.edge?.[1]===id)row.classList.add('is-target')});
  c.r.dataset.kahnSuccess=String(s.success);c.r.dataset.kahnStep=String(c.cursor);c.r.dataset.kahnEvent=s.type;
 },(s,c,p,rect)=>{
  if(s.type==='TAKE'){c.pop(traceScene.nodes[s.current].querySelector('.kahn-node-visual'));c.fly(rect,c.r.querySelector('[data-trace-order] [data-id="'+s.current+'"]'),s.current)}
  if(s.type==='EDGE')c.travel(traceScene.paths[s.edge.join('>')]);
  if(s.type==='UPDATE'){const path=traceScene.paths[s.edge.join('>')];c.fx(path,[{opacity:1},{opacity:0}],{duration:400*c.speed})}
  if(s.type==='ENQUEUE')c.pop(c.r.querySelector('[data-trace-queue] [data-id="'+s.enqueued+'"]'));
  if(s.type==='REMOVE')c.fx(traceScene.nodes[s.removedNode],[{opacity:1},{opacity:0}],{duration:400*c.speed});
  if(s.type==='COMPLETE')c.celebrate();
  if(s.type==='TOPO')c.morph(traceScene,'scattered','topo');
 },controllers,traceScene);
 r=document.getElementById('kahn-complexity');
 register(r,[0,1,2,3,4].map((v)=>({phase:v,text:['Khởi tạo dữ liệu đỉnh đóng góp O(|V|).','Quét cạnh để lập chỉ mục đóng góp O(|E|).','Mỗi người chỉ vào và ra Q nhiều nhất một lần.','Trong vòng lặp, mỗi cạnh chỉ được xét một lần khi xử lý node nguồn.','Cộng các lượt: O(2|V| + 2|E|). Bỏ hệ số hằng, còn O(|V| + |E|).'][v]})),
 (s,c)=>{c.r.querySelectorAll('[data-cost-row]').forEach(n=>{const i=Number(n.dataset.costRow);n.classList.toggle('is-current',i===s.phase);n.classList.toggle('is-counted',i<=s.phase)});c.r.querySelectorAll('[data-sum-line]').forEach(n=>n.style.opacity=Number(n.dataset.sumLine)<=s.phase?'1':'.15');c.r.querySelector('[data-sum-final]').classList.toggle('is-ready',s.phase===4);label(c.r,'[data-narrative]',s.text)},(s,c)=>{c.pop(c.r.querySelector(s.phase<4?'[data-sum-line="'+s.phase+'"]':'[data-sum-final]'))},controllers);
 window.FAMILY_SECTION.initAll(controllers,{scene,register,label,tokens});
 window.DFSLessons.initAll(controllers,{scene,register,label,tokens});
 window.BFS_SECTION.initAll(controllers,{register,label});
 window.OUTLOOK_SECTION.initAll(controllers,register);
 reduced.addEventListener('change',()=>controllers.forEach(c=>{if(c.managedPlayback)c.abort()}));
}
window.KAHN_SECTION={initAll,scene};
})();
