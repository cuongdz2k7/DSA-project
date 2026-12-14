/* Graph people and path-state trees share one owned playback controller. */
(function(){'use strict';
const B=BFSData,D=B.fixture,NS='http://www.w3.org/2000/svg',sex=B.sex,gender=Object.fromEntries(D.persons.map(p=>[p.id,p.gender])),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));let serial=0;
const pathText=p=>B.text(p),prefixes=p=>p.nodeIds.map((_,i)=>p.nodeIds.slice(0,i+1).join('>'));
function arrows(id){return '<defs><marker id="'+id+'" markerWidth="18" markerHeight="16" refX="16" refY="8" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 L17 8 L0 16Z" fill="context-stroke"/></marker></defs>'}
function graph(host,options={}){
 const outside=host.dataset.bfCase==='empty',data=options.fixture||(outside?B.outsideFixture:D),query=options.query||(outside?B.outsideFixture.query:{firstPersonId:'P05',secondPersonId:'P06'}),people=data.persons,edges=data.edges,sourceA=query.firstPersonId,sourceB=query.secondPersonId;
 const marker='bf-arrow-'+(++serial),pos=outside?{Q01:[390,70],Q02:[610,70],Q03:[200,260],Q04:[390,260],Q05:[610,260],Q06:[800,260],Q07:[295,430],Q08:[705,430],Q09:[295,590],Q10:[705,590]}:{P01:[220,90],P02:[520,90],P03:[220,290],P04:[520,290],P05:[220,500],P06:[520,500]};
 const outEdge=e=>outside&&['Q01','Q02'].includes(e[0]);
 const edgePath=([p,c])=>{if(!outside&&p==='P02'&&c==='P05')return 'M584 90 C650 90 660 145 660 205 L660 510 Q660 575 595 575 L285 575 Q220 575 220 539';const a=pos[p],b=pos[c],start=a[1]+39,end=b[1]-43;return 'M'+a[0]+' '+start+' C'+a[0]+' '+((start+end)/2)+' '+b[0]+' '+((start+end)/2)+' '+b[0]+' '+end};
 const bands=outside?'<g class="bf-outside-band"><rect x="285" y="6" width="430" height="118" rx="20"/><text x="500" y="-2">Đời 4 · Cụ chung · ngoài phạm vi</text></g><g class="bf-scope-window"><rect x="105" y="174" width="790" height="465" rx="24"/><text x="500" y="668">Phạm vi ba đời · tối đa hai cạnh từ mỗi nguồn</text></g>'+[[260,'Đời 3'],[430,'Đời 2'],[590,'Đời 1']].map(([y,t])=>'<text class="bf-generation-label" x="15" y="'+y+'">'+t+'</text>').join(''):'';
 host.innerHTML='<svg class="bf-svg" viewBox="'+(outside?'0 -25 1000 715':'0 0 700 590')+'" role="img" aria-label="'+(outside?'Mười người, mười cạnh; Q09 và Q10 chung cụ ở đời thứ tư, ngoài phạm vi ba đời':'Fixture BFS: sáu người, bảy cạnh cha mẹ tới con')+'">'+bands+arrows(marker)+edges.map(e=>'<g><path class="bf-edge-halo" d="'+edgePath(e)+'"/><path class="bf-edge'+(outEdge(e)?' is-outside':'')+'" data-bf-edge="'+e.join('>')+'" d="'+edgePath(e)+'" marker-end="url(#'+marker+')"/><path class="bf-shared-overlay" data-bf-shared="'+e.join('>')+'" d="'+edgePath(e)+'"/></g>').join('')+people.map(p=>'<g class="bf-person" data-bf-person="'+p.id+'" transform="translate('+pos[p.id].join(' ')+')"><g class="kahn-node-visual"><rect x="-65" y="-37" width="130" height="74" rx="15"/><text class="bf-person-id" y="-4">'+p.id+'</text><text class="bf-person-sex" y="22">'+sex[p.gender]+'</text></g></g>').join('')+'</svg><div class="bf-shared-key" hidden><i></i>Cạnh thuộc đường của cả hai nguồn</div>';
 const nodes=Object.fromEntries([...host.querySelectorAll('[data-bf-person]')].map(n=>[n.dataset.bfPerson,n])),paths=Object.fromEntries([...host.querySelectorAll('[data-bf-edge]')].map(n=>[n.dataset.bfEdge,n])),overlays=Object.fromEntries([...host.querySelectorAll('[data-bf-shared]')].map(n=>[n.dataset.bfShared,n]));
 function render(s={}){
  const selected=s.paths||(s.pathA||s.pathB?[s.pathA,s.pathB].filter(Boolean):null),edgeKeys=ps=>ps.flatMap(p=>p.nodeIds.slice(1).map((id,i)=>id+'>'+p.nodeIds[i])),aEdges=new Set(edgeKeys((selected||[]).filter(p=>p.sourceId===sourceA))),bEdges=new Set(edgeKeys((selected||[]).filter(p=>p.sourceId===sourceB)));
  if(s.edge&&s.source)(s.source===sourceA?aEdges:bEdges).add(s.edge.join('>'));
  const edgeSet=new Set([...aEdges,...bEdges]),ids=new Set((selected||[]).flatMap(p=>p.nodeIds));let shared=false;
  host.classList.toggle('is-scope-active',!!s.scope);host.classList.toggle('is-outside-revealed',!!s.revealOutside);if(s.source)host.dataset.bfTraceSource=s.source;else delete host.dataset.bfTraceSource;
  for(const [id,n] of Object.entries(nodes)){const extra=Boolean(s.revealOutside&&['Q01','Q02'].includes(id));n.style.opacity=selected&&!ids.has(id)&&!extra?'.23':'1';n.classList.toggle('is-current',s.current===id);n.classList.toggle('is-focus',(s.focus||[]).includes(id)||extra);n.classList.toggle('is-done',(s.done||[]).includes(id));n.classList.toggle('source-a',id===sourceA);n.classList.toggle('source-b',id===sourceB)}
  for(const [id,p] of Object.entries(paths)){const onA=aEdges.has(id),onB=bEdges.has(id),extra=s.revealOutside&&outEdge(id.split('>'));p.style.opacity=selected&&!edgeSet.has(id)&&!extra?'.16':'1';p.classList.toggle('is-current',s.edge?.join('>')===id);p.classList.toggle('is-evidence',edgeSet.has(id));p.classList.toggle('is-route-a',onA&&!onB);p.classList.toggle('is-route-b',onB&&!onA);p.classList.toggle('is-route-shared',onA&&onB);overlays[id].style.display=onA&&onB?'':'none';shared ||= onA&&onB}
  host.querySelector('.bf-shared-key').hidden=!shared;
 }
 render();return {host,nodes,paths,render,sourceA,sourceB,people,edges};
}
function tree(host,source){
 host.dataset.bfTreeSource=source;host.style.setProperty('--bf-source-color',source==='P05'?'var(--accent-3)':'var(--accent)');host.style.setProperty('--bf-source-tint',source==='P05'?'var(--xw-soft-blue)':'var(--xw-soft-pink)');
 const final=B.makeTrace(source).at(-1),all=final.created,by=new Map(all.map(p=>[B.key(p),p])),children=new Map(all.map(p=>[B.key(p),[]]));all.filter(p=>p.edgeCount).forEach(p=>children.get(p.nodeIds.slice(0,-1).join('>')).push(B.key(p)));
 const leaves=[];function leafOrder(k){if(!children.get(k).length)leaves.push(by.get(k));else children.get(k).forEach(leafOrder)}leafOrder(B.key(all[0]));const xs=new Map(leaves.map((p,i)=>[B.key(p),leaves.length===1?520:180+i*680/(leaves.length-1)]));
 function x(key){if(xs.has(key))return xs.get(key);const a=children.get(key).map(x),v=a.reduce((s,v)=>s+v,0)/a.length;xs.set(key,v);return v}all.forEach(p=>x(B.key(p)));
 const marker='bf-tree-arrow-'+(++serial),pos=p=>[xs.get(B.key(p)),90+p.edgeCount*200];
 host.innerHTML='<svg class="bf-svg" viewBox="0 0 1040 600" role="img" aria-label="Cây trạng thái đường đi từ '+source+'"><g class="bf-tree-rows">'+[0,1,2].map(i=>'<rect x="10" y="'+(15+i*200)+'" width="1020" height="150" rx="22"/><text x="30" y="'+(43+i*200)+'">'+i+' cạnh</text>').join('')+'</g>'+arrows(marker)+all.filter(p=>p.edgeCount).map(p=>{const a=by.get(p.nodeIds.slice(0,-1).join('>')),[ax,ay]=pos(a),[bx,byy]=pos(p);return '<path class="bf-tree-edge" data-bf-tree-edge="'+B.key(p)+'" d="M'+ax+' '+(ay+47)+' C'+ax+' '+((ay+byy)/2)+' '+bx+' '+((ay+byy)/2)+' '+bx+' '+(byy-52)+'" marker-end="url(#'+marker+')"/>'}).join('')+all.map(p=>{const [xx,yy]=pos(p),w=p.edgeCount===0?260:p.edgeCount===1?290:332;return '<g class="bf-path-node" data-bf-path-key="'+B.key(p)+'" data-depth="'+p.edgeCount+'" transform="translate('+xx+' '+yy+')"><g class="kahn-node-visual"><rect x="'+(-w/2)+'" y="-47" width="'+w+'" height="94" rx="17"/><text class="bf-path-text" y="-7">'+esc(pathText(p))+'</text><text class="bf-path-detail" y="25">'+p.ancestorId+' · '+sex[gender[p.ancestorId]]+' · '+p.edgeCount+' cạnh</text></g></g>'}).join('')+'</svg>';
 const nodes=Object.fromEntries([...host.querySelectorAll('[data-bf-path-key]')].map(n=>[n.dataset.bfPathKey,n])),paths=Object.fromEntries([...host.querySelectorAll('[data-bf-tree-edge]')].map(n=>[n.dataset.bfTreeEdge,n]));
 function render(s={}){const created=new Set((s.created||all).map(B.key)),done=new Set(s.processed||[]),selected=s.selected?new Set(s.selected.flatMap(prefixes)):null,current=s.current?B.key(s.current):null;for(const [k,n] of Object.entries(nodes)){n.style.opacity=!created.has(k)?'0':selected&&!selected.has(k)?'.2':'1';n.style.pointerEvents=created.has(k)?'':'none';n.classList.toggle('is-current',k===current);n.classList.toggle('is-done',done.has(k));n.classList.toggle('is-selected',!!selected?.has(k));n.classList.toggle('is-bound',k===current&&s.type==='BOUND')}for(const [k,p] of Object.entries(paths)){p.style.opacity=!created.has(k)?'0':selected&&!selected.has(k)?'.14':'1';p.classList.toggle('is-current',k===current);p.classList.toggle('is-selected',!!selected?.has(k))}}
 render();return {host,all,nodes,paths,render};
}
const edgeIds=path=>path.nodeIds.slice(1).map((parent,i)=>parent+'>'+path.nodeIds[i]);
const popIn=(node,c,delay=0)=>c.fx(node,FGMotion.popFrames(),{duration:340*c.speed,delay:delay*c.speed});

function flyChip(c,from,to,text,side,arc=0,delay=0){
 if(!from||!to)return;
 const end=to.getBoundingClientRect(),dx=end.left+end.width/2-from.left-from.width/2,dy=end.top+end.height/2-from.top-from.height/2;
 const chip=document.createElement('span');
 chip.className='bf-flight-chip '+side;
 chip.textContent=text;
 chip.setAttribute('aria-hidden','true');
 Object.assign(chip.style,{left:(from.left+from.width/2)+'px',top:(from.top+from.height/2)+'px'});
 document.body.append(chip);
 const frames=[0,.25,.5,.75,1].map(t=>({
  transform:'translate(-50%,-50%) translate('+dx*t+'px,'+(dy*t+arc*Math.sin(Math.PI*t))+'px)',
  opacity:t===0||t===1?0:1
 }));
 const animation=c.fx(chip,frames,{duration:520*c.speed,delay:delay*c.speed,easing:'ease-in-out'});
 if(!animation){chip.remove();return}
 c.flights.add(chip);
 const remove=()=>{chip.remove();c.flights.delete(chip)};
 animation.finished.then(remove,remove);
}

function animateRoutes(c,g,paths){
 const shown=new Set();
 paths.forEach((path,i)=>edgeIds(path).forEach((key,j)=>{
  if(shown.has(key))return;
  shown.add(key);
  c.draw(g.paths[key],i*115+j*165,true);
 }));
}

function traceUp(c,path,delay=0,sourceClass=''){
 if(!path||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 const dot=document.createElementNS(NS,'circle');
 dot.setAttribute('class',sourceClass?'kx-dot bf-flow-dot '+sourceClass:'kx-dot');
 dot.setAttribute('r','7');
 dot.style.opacity='0';
 path.ownerSVGElement.append(dot);
 const length=path.getTotalLength();
 const travel=360*c.speed,wait=delay*c.speed;
 c.tween(wait+travel,t=>{
  const elapsed=t*(wait+travel);
  if(elapsed<wait)return;
  const point=path.getPointAtLength(length*(1-(elapsed-wait)/travel));
  dot.setAttribute('cx',point.x);dot.setAttribute('cy',point.y);dot.style.opacity='1';
 },()=>dot.remove());
}

function setupProjectFlow(r,result,register,controllers){
 const rows=[...r.querySelectorAll('[data-bf-flow-step]')];
 const g=graph(r.querySelector('[data-bf-graph="project"]'));
 const {firstPersonId,secondPersonId}=result.query;
 const parents=B.parentsIndex(D)[firstPersonId];
 const example=parents.map(id=>B.path(firstPersonId,[firstPersonId,id]));
 const common=result.commonAncestorIds;
 const sources=[
  {id:firstPersonId,side:'source-a',map:result.firstAncestorPaths},
  {id:secondPersonId,side:'source-b',map:result.secondAncestorPaths}
 ].map(source=>({...source,paths:Object.values(source.map).flat().sort((a,b)=>a.edgeCount-b.edgeCount)}));
 const all=sources.flatMap(source=>source.paths);
 const wires=Object.fromEntries([...r.querySelectorAll('[data-bf-wire]')].map(node=>[node.dataset.bfWire,node]));
 const views=Object.fromEntries([...r.querySelectorAll('[data-bf-flow-view]')].map(node=>[node.dataset.bfFlowView,node]));
 const title=r.querySelector('[data-bf-flow-title]'),caption=r.querySelector('[data-bf-flow-caption]');
 const detail=r.querySelector('[data-bf-flow-detail]');
 const key=id=>'<code class="bf-flow-key" data-bf-flow-key="'+esc(id)+'">'+esc(id)+'</code>';
 r.querySelector('[data-bf-flow-parents]').innerHTML='['+parents.map(key).join('<i>,</i>')+']';
 views.maps.innerHTML=sources.map(({id,side,map})=>
  '<div class="bf-flow-map '+side+'"><b>Key của '+esc(id)+'</b><span class="bf-flow-map-keys">'+Object.keys(map).map(key).join('')+'</span></div>'
 ).join('')+'<div class="bf-flow-map bf-flow-matches" hidden><b>ID chung</b><span class="bf-flow-map-keys">'+common.map(key).join('')+'</span></div>';
 views.full.innerHTML=sources.map(({id,side,map})=>
  '<div class="bf-flow-map '+side+'"><h4>ancestorPaths · '+esc(id)+'</h4><dl class="bf-flow-dict-rows">'+
   Object.entries(map).map(([id,paths])=>'<div><dt>'+key(id)+'</dt><dd><code>['+
    paths.map(path=>esc(pathText(path))).join(', ')+']</code></dd></div>').join('')+'</dl></div>'
 ).join('');
 views.result.innerHTML=[
  [common.length,'ID chung'],[result.paths.length,'path'],[result.evidencePersons.length,'người'],[result.evidenceEdges.length,'cạnh']
 ].map(([count,label])=>'<div><b>'+count+'</b><span>'+label+'</span></div>').join('');
 const metrics=[...views.result.querySelectorAll('b')];
 const pathList=r.querySelector('[data-bf-flow-paths]');
 const peopleMerged=new Set(),edgesMerged=new Set(),pathsMerged=new Set();
 const pairs=common.flatMap(id=>sources[0].map[id].flatMap(left=>
  sources[1].map[id].map(right=>({id,left,right}))
 ));
 const evidenceSteps=pairs.map((pair,i)=>{
  const paths=[pair.left,pair.right],edges=[...new Set(paths.flatMap(edgeIds))];
  const added=edges.filter(edge=>!edgesMerged.has(edge));
  paths.forEach(path=>{pathsMerged.add(path);path.nodeIds.forEach(id=>peopleMerged.add(id))});
  edges.forEach(edge=>edgesMerged.add(edge));
  return {
   phase:3,pair,pairIndex:i,added,merged:[...pathsMerged],peopleCount:peopleMerged.size,edgeCount:edgesMerged.size,hold:2050
  };
 });
 const fullEvidence={phase:3,merged:result.paths,peopleCount:result.evidencePersons.length,edgeCount:result.evidenceEdges.length,hold:1700};
 const mapCards=[...views.maps.querySelectorAll('.bf-flow-map')],matchCard=mapCards.at(-1);
 const stages=[
  {view:'index',title:'Tra cha mẹ của P05',caption:'Vì sao cần danh sách kề ngược?',detail:'FamilyGraph lưu cạnh cha mẹ → con. parentsByChild giúp BFS tra theo chiều ngược lại, từ ID người con đến các ID cha mẹ.'},
  {view:'full',title:'Hai lượt BFS tạo hai ancestorPaths',caption:'Key là ID cuối · Value là danh sách path',detail:'Mỗi source giữ toàn bộ path trong phạm vi ba đời. Ví dụ, key P02 của P05 có hai path, nên cả hai được dùng để dựng bằng chứng.'},
  {view:'maps',title:'Đối chiếu key của hai dictionary',caption:'Một ID chung xuất hiện trong cả hai lượt BFS',detail:'Lấy giao các key và sắp xếp theo ID. Mỗi ID trong phần giao là một vertex mà cả hai source đều tới được trong phạm vi ba đời.'},
  {view:'result',title:'Đồ thị bằng chứng hoàn chỉnh',caption:'Ba đường nối minh họa từ năm path BFS',detail:'RelationshipResult lưu năm path từ source đến tổ tiên chung. Đồ thị gộp các cạnh trùng và giữ chiều cha mẹ → con.'}
 ];
 const firstEvidence=stages.length-1;
 const events=[...stages.slice(0,firstEvidence).map((_,phase)=>({phase,hold:1550})),...evidenceSteps,fullEvidence];
 pathList.innerHTML=common.map(id=>'<div class="bf-flow-evidence-group"><h4>Qua '+esc(id)+'</h4>'+
  evidenceSteps.map(({pair},i)=>pair.id===id
   ?'<button type="button" class="bf-flow-path" data-bf-evidence-step="'+(firstEvidence+i)+'"><span class="bf-flow-path-chain"><span class="source-a">'+pair.left.nodeIds.slice(0,-1).map(esc).join('–')+'–</span><b>'+esc(id)+'</b><span class="source-b">–'+pair.right.nodeIds.slice(0,-1).reverse().map(esc).join('–')+'</span></span></button>'
   :'').join('')+'</div>'
 ).join('')+'<button type="button" class="bf-flow-path bf-flow-path-all" data-bf-evidence-step="'+(events.length-1)+'">Toàn bộ bằng chứng</button>';
 const pathButtons=[...pathList.querySelectorAll('button')];
 function wirePacket(c,name,text,side='',delay=0){
  const wire=wires[name],matrix=wire.getScreenCTM(),len=wire.getTotalLength();
  if(!matrix)return;
  const points=Array.from({length:17},(_,i)=>wire.getPointAtLength(len*i/16).matrixTransform(matrix));
  const packet=document.createElement('span');
  packet.className='bf-flight-chip bf-flow-flight '+side;
  packet.textContent=text;
  packet.setAttribute('aria-hidden','true');
  Object.assign(packet.style,{left:points[0].x+'px',top:points[0].y+'px'});
  document.body.append(packet);
  const animation=c.fx(packet,points.map(({x,y},i)=>({
   transform:'translate(-50%,-50%) translate('+(x-points[0].x)+'px,'+(y-points[0].y)+'px)',
   opacity:i===0||i===16?0:1
  })),{duration:(name==='paths'?650:320)*c.speed,delay:delay*c.speed,easing:'linear'});
  if(!animation){packet.remove();return}
  c.flights.add(packet);
  const remove=()=>{packet.remove();c.flights.delete(packet)};
  animation.finished.then(remove,remove);
 }
 function popAt(c,el,delay){
  c.fx(el,FGMotion.popFrames(.86),{duration:270*c.speed,delay:delay*c.speed});
 }
 function renderEvidence(state){
  const active=state.phase===3,{pair,pairIndex}=state;
  pathList.hidden=!active;
  g.host.classList.toggle('bf-flow-evidence-mode',active);
  g.host.classList.toggle('is-selecting',!!pair);
  const currentEdges=new Set(pair?[...edgeIds(pair.left),...edgeIds(pair.right)]:[]);
  for(const [edge,line] of Object.entries(g.paths))line.classList.toggle('bf-flow-active-edge',currentEdges.has(edge));
  for(const [id,node] of Object.entries(g.nodes))node.classList.toggle('bf-flow-active-node',!!(pair?.left.nodeIds.includes(id)||pair?.right.nodeIds.includes(id)));
  if(!active){delete r.dataset.bfEvidenceStep;return}
  const merged=state.merged.length,index=pair?firstEvidence+pairIndex:events.length-1;
  r.dataset.bfEvidenceStep=pair?String(pairIndex+1):'all';
  pathButtons.forEach((button,i)=>{
   button.classList.toggle('is-merged',!pair||i<=pairIndex);
   button.setAttribute('aria-pressed',String(Number(button.dataset.bfEvidenceStep)===index));
  });
  [common.length,merged,state.peopleCount,state.edgeCount].forEach((value,i)=>metrics[i].textContent=value);
  if(pair){
   title.textContent='Ghép đường bằng chứng '+(pairIndex+1)+' / '+pairs.length;
   caption.textContent=pathText(pair.left)+' + '+pathText(pair.right)+' · Gặp tại '+pair.id;
   detail.textContent='Hai path gặp nhau ở cùng một tổ tiên. Thêm '+state.added.length+' cạnh mới vào đồ thị bằng chứng, giữ chiều cha mẹ → con.';
  }
 }
 const lesson=register(r,events,state=>{
  const {phase,pair,merged}=state;
  const stage=stages[phase],matching=phase===2;
  r.dataset.bfPipeline=phase;
  g.render({focus:pair?[pair.id]:phase>=2?common:phase===0?parents:[],paths:[example,all,null,merged][phase]});
  rows.forEach((row,i)=>{
   row.classList.toggle('is-current',i===phase);
   row.classList.toggle('is-done',i<phase);
   if(i===phase)row.setAttribute('aria-current','step');else row.removeAttribute('aria-current');
  });
  Object.values(wires).forEach((wire,i)=>wire.classList.toggle('is-used',phase>=Math.min(i+1,3)));
  for(const [name,view] of Object.entries(views))view.hidden=name!==stage.view;
  views.maps.classList.toggle('is-intersecting',matching);
  matchCard.hidden=!matching;
  for(const chip of views.maps.querySelectorAll('.bf-flow-key')){
   const isCommon=common.includes(chip.dataset.bfFlowKey);
   chip.classList.toggle('is-match',matching&&isCommon);
   chip.classList.toggle('is-only',matching&&!isCommon);
  }
  title.textContent=stage.title;caption.textContent=stage.caption;detail.textContent=stage.detail;
  renderEvidence(state);
 },(state,c,previous)=>{
  const {phase,pair}=state;
  const entering=phase!==previous.phase;
  if(entering)c.pop(rows[phase].querySelector('.bf-flow-number'));
  if(phase===1){
   c.draw(wires.index);wirePacket(c,'index','Index');
   const drawn=new Set();
   sources.forEach(({id,side,map,paths},i)=>{
    const offset=240+i*260;
    c.pop(g.nodes[id].querySelector('.kahn-node-visual'));
    for(const path of paths){
     const edge=edgeIds(path).at(-1);
     if(!edge||drawn.has(edge))continue;
     drawn.add(edge);
     const delay=offset+(path.edgeCount-1)*245;
     c.draw(g.paths[edge],delay,true);traceUp(c,g.paths[edge],delay,side);
    }
    for(const row of views.full.children[i].querySelectorAll('.bf-flow-dict-rows>div')){
     const id=row.querySelector('.bf-flow-key').dataset.bfFlowKey;
     const distance=Math.min(...map[id].map(p=>p.edgeCount));
     popIn(row,c,offset+130+distance*200);
    }
   });
  }
  if(phase===2){
   c.draw(wires.keys);wirePacket(c,'keys','Key');
   common.forEach((id,i)=>{
    const target=matchCard.querySelector('[data-bf-flow-key="'+id+'"]'),delay=150+i*160;
    sources.forEach(({side},j)=>{
     const chip=mapCards[j].querySelector('[data-bf-flow-key="'+id+'"]');
     flyChip(c,chip.getBoundingClientRect(),target,id,side+' bf-flow-flight',j?12:20,delay);
    });
    popAt(c,target,delay+460);c.pop(g.nodes[id].querySelector('.kahn-node-visual'));
   });
  }
  if(phase===3){
   if(entering){
    c.draw(wires.common);c.draw(wires.paths);
    wirePacket(c,'common',common.length+' ID','',140);
    sources.forEach(({id,side},i)=>wirePacket(c,'paths',id,side,100+i*145));
    pathList.querySelectorAll('.bf-flow-evidence-group,.bf-flow-path-all').forEach((item,i)=>popIn(item,c,120+i*75));
   }
   if(pair){
    const ancestor = g.nodes[pair.id].querySelector('.kahn-node-visual');
    c.fx(ancestor, [{transform:'scale(.92)'}, {transform:'scale(1)'}], {duration:330*c.speed});
   }
   const previousEdges = new Set(entering ? [] : previous.merged.flatMap(edgeIds));
   const newEdges = [...new Set(state.merged.flatMap(edgeIds))].filter(edge=>!previousEdges.has(edge));
   newEdges.forEach((edge,i)=>c.draw(g.paths[edge],i*95));
  }

 },controllers);
 pathButtons.forEach(button=>button.addEventListener('click',()=>{
  FGMotion.cancel();
  const next = Number(button.dataset.bfEvidenceStep);
  const previous = lesson.state;
  const goingBack = next < lesson.cursor;
  lesson.set(next,true);
  if(goingBack)lesson.effectContent(lesson.state,lesson,previous);
 }));
 const intro=lesson.intro.bind(lesson);
 lesson.intro=()=>{
  intro();
  rows.forEach((row,i)=>popIn(row,lesson,130+i*70));
  if(lesson.cursor!==0)return;
  views.index.querySelectorAll('[data-bf-flow-key]').forEach((key,i)=>popAt(lesson,key,380+i*105));

 };
}

function setupInputOutput(r,result,negative,register,controllers){
 const tabs=[...r.querySelectorAll('[data-bf-example-tab]')];
 const related=graph(r.querySelector('[data-bf-graph="io"]'));
 const unrelated=graph(r.querySelector('[data-bf-graph="io-empty"]'));
 const sourcePaths=queryResult=>[queryResult.firstAncestorPaths,queryResult.secondAncestorPaths].flatMap(paths=>Object.values(paths).flat());
 const modes={
  related:[
   {message:'Bắt đầu từ P05 và P06, lần ngược tới cha mẹ và ông bà.'},
   {paths:result.paths,focus:result.commonAncestorIds,message:'Cả P05 và P06 đều có path đến P01 và P02 trong tối đa hai cạnh.'}
  ],
  unrelated:[
   {message:'Lần ngược từ Q09 và Q10, tối đa hai cạnh từ mỗi nguồn.'},
   {paths:sourcePaths(negative),scope:true,message:'Dừng ở ông bà. Cụ chung nằm ngoài phạm vi ba đời.'}
  ]
 };
 const events=mode=>modes[mode].map(state=>({...state,mode}));
 const render=state=>{
  const positive=state.mode==='related';
  tabs.forEach(tab=>{
   const selected=tab.dataset.bfExampleTab===state.mode;
   tab.setAttribute('aria-selected',String(selected));
   tab.tabIndex=selected?0:-1;
   r.querySelector('#'+tab.getAttribute('aria-controls')).hidden=!selected;
  });
  const g=positive?related:unrelated;
  g.render({paths:state.paths,focus:state.focus,scope:state.scope});
  r.querySelector('.bf-io-panel:not([hidden]) [data-bf-example-message]').textContent=state.message;
 };
 const c=register(r,events('related'),render,(state,controller)=>{
  animateRoutes(controller,state.mode==='related'?related:unrelated,state.paths||[]);
  popIn(r.querySelector('.bf-io-panel:not([hidden]) [data-bf-example-message]'),controller,180);
 },controllers);
 function select(mode){
  FGMotion.cancel();
  c.abort();
  c.events=events(mode);
  c.reset();
 }
 tabs.forEach(tab=>{tab.onclick=()=>select(tab.dataset.bfExampleTab)});
 document.addEventListener('keydown',e=>{
  const index=tabs.indexOf(e.target);
  if(index<0||!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return;
  e.preventDefault();
  e.stopImmediatePropagation();
  const next=tabs[e.key==='Home'?0:e.key==='End'?tabs.length-1:(index+1)%tabs.length];
  select(next.dataset.bfExampleTab);
  next.focus();
 },true);
}

function ancestorSetLabel(id){
 return '<span data-math="A(\\mathrm{'+esc(id)+'})"></span>';
}

function ancestorChip(id,side){
 return '<code class="bf-ancestor-chip '+side+'" data-ancestor-id="'+esc(id)+'">'+esc(id)+'</code>';
}

function setupAncestorSets(r,result,register,controllers){
 const maps=[result.firstAncestorPaths,result.secondAncestorPaths];
 const ids=[result.query.firstPersonId,result.query.secondPersonId];
 const sides=['source-a','source-b'];
 const tableHost=r.querySelector('[data-bf-ancestor-tables]');
 const summary=r.querySelector('[data-bf-ancestor-summary]');
 tableHost.innerHTML=maps.map((map,i)=>'<article class="bf-sets-panel '+sides[i]+'"><h3><code>ancestorPaths</code> của '+esc(ids[i])+'</h3>'+
  '<table><thead><tr><th scope="col">Key</th><th scope="col">Value trong <code>ancestorPaths</code></th><th scope="col">ID đưa vào <span data-math="A(s)"></span></th></tr></thead><tbody>'+
  Object.entries(map).map(([id,paths])=>'<tr data-ancestor-row="'+esc(id)+'" class="'+(paths.length>1?'has-many-paths':'')+'"><th scope="row">'+ancestorChip(id,sides[i])+'</th>'+
   '<td><code>['+paths.map(path=>'['+path.nodeIds.map(esc).join(', ')+']').join(', ')+']</code></td><td><span class="bf-sets-entry">'+ancestorChip(id,sides[i])+'</span></td></tr>').join('')+
  '</tbody></table></article>').join('');
 summary.innerHTML=maps.map((map,i)=>'<div class="bf-sets-strip '+sides[i]+'"><b>'+ancestorSetLabel(ids[i])+'</b><div>'+
  Object.keys(map).map(id=>ancestorChip(id,sides[i])).join('')+'</div></div>').join('');
 const panels=[...tableHost.children];
 const messages=[
  'Path 0 cạnh đưa chính source vào tập.',
  'Hai path đến P02 cùng nằm dưới một key, nên P02 xuất hiện một lần trong tập.',
  'Hai tập ID này là đầu vào của phép giao ở slide tiếp theo.'
 ];
 register(r,messages.map((message,phase)=>({message,phase,hold:1750})),({phase,message})=>{
  panels.forEach((panel,i)=>{
   panel.classList.toggle('is-extracted',phase>i);
   panel.classList.toggle('is-extracting',phase===i+1);
   summary.children[i].classList.toggle('is-concealed',phase<=i);
  });
  r.querySelector('[data-bf-ancestor-status]').textContent=message;
 },({phase},c)=>{
  const panel=panels[phase-1],side=sides[phase-1];
  for(const [i,row] of [...panel.querySelectorAll('tbody tr')].entries()){
   const from=row.querySelector('th code'),to=row.querySelector('.bf-sets-entry code');
   const delay=i*185+(row.classList.contains('has-many-paths')?110:0);
   const value=row.querySelector('td code');
   c.fx(value,[{background:'transparent'},{background:'var(--xw-soft-purple)'},{background:'transparent'}],{duration:420*c.speed,delay:i*185*c.speed});
   flyChip(c,from.getBoundingClientRect(),to,from.textContent,side,-15,delay);
   popIn(to,c,delay+420);
  }
  popIn(summary.children[phase-1],c,955);
 },controllers);
}

function setupIntersection(r,result,negative,register,controllers){
 const board=r.querySelector('[data-bf-compare-board]');
 const status=r.querySelector('[data-bf-compare-status]');
 const buttons=[...r.querySelectorAll('[data-bf-intersection-mode]')];
 const cases={bfs:result,empty:negative};
 function prepare(data){
  const ids=[data.query.firstPersonId,data.query.secondPersonId];
  const sets=[Object.keys(data.firstAncestorPaths),Object.keys(data.secondAncestorPaths)];
  const shared=data.commonAncestorIds;
  const expression=shared.length?'\\{'+shared.map(id=>'\\mathrm{'+id+'}').join(',\\,')+'\\}':'\\varnothing';
  board.innerHTML=['source-a','source-b'].map((side,i)=>'<section class="bf-compare-source '+side+'"><h3>'+ancestorSetLabel(ids[i])+'</h3><div class="bf-compare-ids">'+
   sets[i].map(id=>ancestorChip(id,side)).join('')+'</div></section>').join('')+
   '<section class="bf-compare-tray"><h3>Phần giao <span data-math="C"></span></h3><div class="bf-compare-collection">'+
   shared.map(id=>ancestorChip(id,'is-common')).join('')+'<span data-compare-wait>Đang chờ đối chiếu</span>'+
   '<span data-compare-empty data-math="\\varnothing"></span></div><p class="bf-compare-formula is-concealed" data-math="C='+expression+',\\quad |C|='+shared.length+'"></p></section>';
  const by=selector=>board.querySelector(selector);
  return {
   sets,shared,sourcePanels:[...board.querySelectorAll('.bf-compare-source')],
   wait:by('[data-compare-wait]'),empty:by('[data-compare-empty]'),formula:by('.bf-compare-formula'),
   chips:[...board.querySelectorAll('.bf-compare-source .bf-ancestor-chip')],
   collected:[...board.querySelectorAll('.bf-compare-collection .bf-ancestor-chip')],
   events:[
    {count:0,hold:1350},
    ...shared.map((id,i)=>({id,count:i+1,hold:1550})),
    ...(!shared.length?[{scan:true,count:0,hold:2500}]:[]),
    {count:shared.length,done:true,hold:1600}
   ]
  };
 }
 let scene=prepare(result);
 const lesson=register(r,scene.events,state=>{
  const scanning=Boolean(state.scan),matching=Boolean(state.id);
  const emptyCase=scene.shared.length===0;
  scene.chips.forEach(chip=>{
   chip.classList.toggle('is-current',chip.dataset.ancestorId===state.id);
   chip.classList.toggle('is-muted',Boolean(state.done&&!scene.shared.includes(chip.dataset.ancestorId)));
  });
  scene.collected.forEach((chip,i)=>chip.classList.toggle('is-concealed',i>=state.count));
  scene.wait.hidden=Boolean(state.count||state.done);
  scene.empty.hidden=!(state.done&&emptyCase);
  scene.formula.classList.toggle('is-concealed',!state.done);
  status.dataset.outcome=state.done?(emptyCase?'empty':'related'):'';
  status.textContent=state.done
   ?emptyCase?'Chưa tìm thấy quan hệ huyết thống trong phạm vi ba đời trên dữ liệu hiện có. Tổ tiên chung của Q09 và Q10 nằm ở đời thứ tư.'
    :'Có ít nhất một tổ tiên chung. Truy vấn xác định cặp này có quan hệ huyết thống trong phạm vi ba đời.'
   :scanning?'Kiểm tra từng ID của Q09 trong toàn bộ tập A(Q10).'
    :matching?state.id+' xuất hiện ở cả hai tập. Đưa một thẻ '+state.id+' vào C.'
     :'Đối chiếu các ID từ hai tập. Khay C sẽ nhận những ID xuất hiện ở cả hai bên.';
 },(state,c)=>{
  if(state.id){
   const copies=scene.chips.filter(chip=>chip.dataset.ancestorId===state.id);
   const destination=scene.collected[state.count-1];
   copies.forEach((chip,i)=>flyChip(c,chip.getBoundingClientRect(),destination,state.id,i?'source-b':'source-a',i?20:-20));
   popIn(destination,c,460);
  }
  if(state.scan){
   scene.sourcePanels[0].querySelectorAll('.bf-ancestor-chip').forEach((chip,i)=>{
    const delay=i*440;
    c.fx(chip,[{boxShadow:'none'},{boxShadow:'0 0 0 3px var(--accent-3)'},{boxShadow:'none'}],{duration:380*c.speed,delay:delay*c.speed});
    c.fx(scene.sourcePanels[1],[{borderColor:'transparent'},{borderColor:'var(--accent)'},{borderColor:'transparent'}],{duration:380*c.speed,delay:delay*c.speed,fill:'none'});
   });
  }
  if(state.done){
   if(!scene.shared.length)c.pop(scene.empty);
   popIn(status,c);
  }
 },controllers);
 buttons.forEach(button=>button.addEventListener('click',()=>{
  if(button.getAttribute('aria-pressed')==='true')return;
  FGMotion.cancel();lesson.abort();
  scene=prepare(cases[button.dataset.bfIntersectionMode]);
  lesson.events=scene.events;lesson.cursor=0;lesson.refresh();lesson.intro();
  buttons.forEach(item=>item.setAttribute('aria-pressed',String(item===button)));
 }));
 const intro=lesson.intro.bind(lesson);
 lesson.intro=()=>{intro();if(lesson.cursor===0)scene.chips.forEach((chip,i)=>popIn(chip,lesson,i*42))};
}
function setupEvidenceTrace(r,result,register,controllers){
 const {firstPersonId,secondPersonId}=result.query;
 const shared=result.commonAncestorIds;
 const sources=[
  {id:firstPersonId,side:'source-a',map:result.firstAncestorPaths},
  {id:secondPersonId,side:'source-b',map:result.secondAncestorPaths}
 ];
 const graphView=graph(r.querySelector('[data-bf-graph="evidence-trace"]'));
 const lookup=selector=>r.querySelector(selector);
 const sourceHost=lookup('[data-bf-proof-sources]');
 const extract=graph(lookup('[data-bf-proof-extract]'));
 extract.host.querySelector('svg').setAttribute('viewBox','135 40 550 550');
 extract.host.querySelector('svg').setAttribute('aria-label','Hai path được trích từ đồ thị bằng chứng');
 const ledger=lookup('[data-bf-proof-ledger]');
 const title=lookup('[data-bf-proof-title]'),message=lookup('[data-bf-proof-message]'),count=lookup('[data-bf-proof-count]');
 lookup('[data-bf-proof-shared]').textContent='commonAncestorIds = ['+shared.join(', ')+']';

 sourceHost.innerHTML=sources.map(({id,side,map})=>'<section class="bf-pair-source '+side+'"><h3>Path từ <code>'+esc(id)+'</code></h3><div class="bf-pair-groups">'+
  shared.map(ancestorId=>'<div class="bf-pair-group" data-proof-group="'+esc(ancestorId)+'"><h4>Đến '+esc(ancestorId)+'</h4><div>'+
   map[ancestorId].map(path=>'<code class="bf-pair-input" data-proof-key="'+esc(B.key(path))+'">'+esc(pathText(path))+'</code>').join('')+
   '</div></div>').join('')+'</div></section>').join('');
 const groups=[...sourceHost.querySelectorAll('[data-proof-group]')];
 const inputs=new Map([...sourceHost.querySelectorAll('[data-proof-key]')].map(node=>[node.dataset.proofKey,node]));

 const pairs=[];
 const events=[{kind:'start',joined:0,merged:[],hold:1400}];
 const storedPaths=new Map(),storedEdges=new Set();
 for(const ancestorId of shared){
  const [leftPaths,rightPaths]=sources.map(({map})=>map[ancestorId]);
  events.push({kind:'group',ancestorId,leftCount:leftPaths.length,rightCount:rightPaths.length,joined:pairs.length,merged:[...storedPaths.values()],hold:1550});
  for(const left of leftPaths)for(const right of rightPaths){
   const pair=[left,right],activeEdges=[...new Set(pair.flatMap(edgeIds))];
   const newEdges=activeEdges.filter(edge=>!storedEdges.has(edge));
   pair.forEach(path=>storedPaths.set(B.key(path),path));
   activeEdges.forEach(edge=>storedEdges.add(edge));
   pairs.push({ancestorId,pair});
   events.push({kind:'pair',ancestorId,pair,activeEdges,newEdges,joined:pairs.length,merged:[...storedPaths.values()],hold:3350});
  }
 }
 events.push({kind:'summary',joined:pairs.length,merged:[...storedPaths.values()],hold:1700});
 function chain(ids,side){
  return ids.map(id=>'<code class="'+side+'">'+esc(id)+'</code>').join('<span class="bf-pair-link" aria-hidden="true"></span>');
 }
 function splitPair([left,right]){
  return [left.nodeIds.slice(0,-1),right.nodeIds.slice(0,-1).reverse()];
 }
 ledger.innerHTML=pairs.map(({ancestorId,pair})=>{
  const [left,right]=splitPair(pair);
  return '<li><strong>Qua '+esc(ancestorId)+'</strong><div class="bf-pair-ledger-chain">'+chain(left,'source-a')+
   '<span class="bf-pair-link" aria-hidden="true"></span><code class="bf-pair-ledger-end">'+esc(ancestorId)+'</code>'+
   '<span class="bf-pair-link" aria-hidden="true"></span>'+chain(right,'source-b')+'</div></li>';
 }).join('');
 const evidenceRows=[...ledger.children];

 function groupPaths(state){
  return state.kind==='group'?sources.flatMap(({map})=>map[state.ancestorId]):[];
 }
 function render(state,c){
  const {kind,ancestorId,pair,joined,merged}=state;
  const summary=kind==='summary';
  const keys=(pair||[]).map(B.key);
  r.dataset.bfProofStage=kind;
  groups.forEach(group=>{
   group.classList.toggle('is-active',group.dataset.proofGroup===ancestorId);
   group.classList.toggle('is-muted',Boolean(ancestorId)&&group.dataset.proofGroup!==ancestorId);
  });
  for(const [key,input] of inputs)input.classList.toggle('is-selected',keys.includes(key));

  const preview=groupPaths(state);
  const displayedPaths=[...merged,...preview];
  const activePaths=pair||preview;
  const allEdges=new Set(merged.flatMap(edgeIds));
  const activeEdges=new Set(activePaths.flatMap(edgeIds));
  const activePeople=new Set(activePaths.flatMap(path=>path.nodeIds));
  graphView.render({paths:displayedPaths,focus:ancestorId?[ancestorId]:summary?shared:[]});
  for(const [edge,line] of Object.entries(graphView.paths)){
   line.classList.toggle('is-pair-active',activeEdges.has(edge));
   line.classList.toggle('is-pair-context',activePaths.length>0&&allEdges.has(edge)&&!activeEdges.has(edge));
  }
  for(const [id,node] of Object.entries(graphView.nodes)){
   node.classList.toggle('is-pair-context',activePaths.length>0&&!activePeople.has(id));
  }
  count.textContent=allEdges.size+' cạnh'+(kind==='pair'?' · +'+state.newEdges.length+' mới':kind==='group'?' đã ghép':'');
  count.dataset.edges=allEdges.size;
  evidenceRows.forEach((row,i)=>row.classList.toggle('is-concealed',i>=joined));
  extract.render({paths:pair||[],focus:ancestorId?[ancestorId]:[]});
  for(const [id,node] of Object.entries(extract.nodes))node.style.visibility=activePeople.has(id)?'visible':'hidden';

  if(kind==='start'){
   title.textContent='Hai danh sách path từ BFS';
   message.textContent='Chọn một ID chung để lấy các path kết thúc tại ID đó.';
  }else if(kind==='group'){
   const {leftCount,rightCount}=state;
   title.textContent='Xét '+ancestorId+' · '+leftCount+' path từ '+firstPersonId+' × '+rightCount+' path từ '+secondPersonId+' = '+leftCount*rightCount+' cặp';
   message.textContent='Mỗi cặp lấy một path từ P05 và một path từ P06 cùng đến '+ancestorId+'.';
  }else if(kind==='pair'){
   const reused=keys[1]===c.events[c.cursor-1]?.pair?.map(B.key)[1];
   title.textContent='Cặp '+joined+' / '+pairs.length+' · Hai nhánh gặp tại '+ancestorId;
   message.textContent=reused?'Giữ path hồng và đổi path xanh. Đồ thị chỉ thêm cạnh '+state.newEdges.join(', ').replaceAll('>',' → ')+'.':
    'Ghép hai path tại '+ancestorId+'. Đồ thị nhận thêm '+state.newEdges.length+' cạnh.';
  }else{
   title.textContent='Kết quả của bước 4';
   message.textContent='RelationshipResult.paths lưu từng path từ source đến tổ tiên chung. Đồ thị bằng chứng lấy hợp các đỉnh và cạnh trên những path đó.';
  }
 }

 register(r,events,render,(state,c,previous)=>{
  if(state.kind==='summary')return;
  const pathsToTrace=state.pair||groupPaths(state);
  const previousEdges=new Set([...previous.merged,...groupPaths(previous)].flatMap(edgeIds));
  const newEdges=(state.activeEdges||[]).filter(edge=>!previousEdges.has(edge));
  const tracedEdges=new Set();
  pathsToTrace.forEach(path=>{
   const side=path.sourceId===firstPersonId?'source-a':'source-b';
   edgeIds(path).forEach((edge,depth)=>{
    if(tracedEdges.has(edge))return;
    tracedEdges.add(edge);
    const drawIndex=newEdges.indexOf(edge);
    const ready=drawIndex<0?0:380+drawIndex*85;
    traceUp(c,graphView.paths[edge],Math.max(ready,260+depth*360),side);
   });
  });
  if(!state.pair)return;

  function drawThenArrow(line,delay,duration){
   const length=line.getTotalLength();
   const dash=length+' '+length;
   c.fx(line,[{strokeDasharray:dash,strokeDashoffset:length},{strokeDasharray:dash,strokeDashoffset:0}],
    {delay:delay*c.speed,duration:duration*c.speed});
   // SVG markers stay visible even where the path's dash hides the stroke.
   c.fx(line,[{markerEnd:'none'},{markerEnd:'none'}],{duration:(delay+duration)*c.speed});
  }
  newEdges.forEach((edge,i)=>drawThenArrow(graphView.paths[edge],i*85,380));
  const extractionStart=newEdges.length?630:130;
  const ids=[...new Set(state.pair.flatMap(path=>[...path.nodeIds].reverse()))];
  ids.forEach((id,i)=>{
   const destination=extract.nodes[id].querySelector('.kahn-node-visual');
   const side=id===state.ancestorId?'':state.pair[0].nodeIds.includes(id)?'source-a':'source-b';
   const delay=extractionStart+i*55;
   flyChip(c,graphView.nodes[id].getBoundingClientRect(),destination,id,side,0,delay);
   popIn(destination,c,delay+430);
  });
  const verticesReady=extractionStart+(ids.length-1)*55+770;
  state.activeEdges.forEach((edge,i)=>drawThenArrow(extract.paths[edge],verticesReady+i*55,380));

  const row=evidenceRows[state.joined-1],chain=row.querySelector('.bf-pair-ledger-chain');
  const resultStart=verticesReady+(state.activeEdges.length-1)*55+400;
  state.pair.forEach((path,i)=>flyChip(c,extract.nodes[path.sourceId].getBoundingClientRect(),
   chain.querySelector(i?'.source-b:last-child':'.source-a'),pathText(path),sources[i].side,0,resultStart));
  popIn(row,c,resultStart+460);
 },controllers);
}

function initAll(controllers,H){
 const {register,label}=H,result=B.check(),traces={P05:B.makeTrace('P05'),P06:B.makeTrace('P06')};
 const get=(r,name)=>r.querySelector('[data-bf-graph="'+name+'"]'),makeTree=(r,name,source)=>tree(r.querySelector('[data-bf-tree="'+name+'"]'),source);
 const negative=B.check(B.outsideFixture,'Q09','Q10');
 setupInputOutput(document.getElementById('relationship-input-output'),result,negative,register,controllers);
 let r;
 r=document.getElementById('relationship-path-idea');
 const idea=graph(get(r,'idea')),two=result.firstAncestorPaths.P02;
 register(r,[0,1,2].map(n=>({n})),(s,c)=>{
  idea.render({paths:s.n?two.slice(0,s.n):[B.path('P05',['P05'])],focus:['P02']});
  edgeIds(two[1]).forEach(key=>idea.paths[key].classList.toggle('bf-secondary-route',s.n===2));
  c.r.querySelectorAll('[data-bf-ancestor-route]').forEach((node,i)=>{
   node.classList.toggle('is-concealed',i>=s.n);
   node.classList.toggle('is-current',i===s.n-1);
  });
  c.r.toggleAttribute('data-bf-ancestor-complete',s.n===2);
 },(s,c)=>{
  if(!s.n)return;
  edgeIds(two[s.n-1]).forEach((key,i)=>{
   // Delay the second segment so the marker climbs from child to parent in order.
   c.draw(idea.paths[key],i*350,true);
   traceUp(c,idea.paths[key],i*350);
  });
  popIn(c.r.querySelectorAll('[data-bf-ancestor-route]')[s.n-1],c,350*s.n);
  if(s.n===2){c.pop(c.r.querySelector('[data-bf-ancestor-key]'));c.pop(idea.nodes.P02.querySelector('.kahn-node-visual'))}
 },controllers);
 r=document.getElementById('relationship-bfs-trace');const tg=graph(get(r,'trace'));let tt=makeTree(r,'trace','P05');
 function buildMap(root,source){const map=traces[source].at(-1).ancestorPaths;root.querySelector('[data-bf-map]').innerHTML=Object.entries(map).map(([id,ps])=>'<div class="bf-map-row" data-bf-map-row="'+id+'"><b>'+id+' <small>'+sex[gender[id]]+'</small><em data-bf-map-count></em></b>'+ps.map((_,i)=>'<code data-bf-path-slot="'+i+'">—</code>').join('')+'</div>').join('')}
 buildMap(r,'P05');
 const traceController=register(r,traces.P05,(s,c)=>{const queue=c.r.querySelector('[data-bf-queue]');c.bfQueueRect=queue.firstElementChild?.getBoundingClientRect();c.r.dataset.bfTraceSource=s.source;tg.render({source:s.source,current:s.current?.ancestorId,edge:s.edge,done:s.type==='RESULT'?Object.keys(s.ancestorPaths):[]});tt.render(s);for(const n of c.r.querySelectorAll('[data-bf-map-row]')){const ps=s.ancestorPaths[n.dataset.bfMapRow]||[];n.querySelector('[data-bf-map-count]').textContent=ps.length+' đường';n.querySelectorAll('[data-bf-path-slot]').forEach((slot,i)=>slot.textContent=ps[i]?pathText(ps[i]):'—');n.classList.toggle('is-current',s.type==='RECORD'&&s.current.ancestorId===n.dataset.bfMapRow)}queue.innerHTML=s.queue.length?s.queue.map(p=>'<span class="bf-q-chip" data-bf-queue-key="'+B.key(p)+'">'+pathText(p)+'</span>').join(''):'<span class="bf-empty">∅ · queue rỗng</span>';label(c.r,'[data-bf-title]',s.title);label(c.r,'[data-bf-message]',s.message);c.r.querySelectorAll('[data-bf-source]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.bfSource===s.source)));c.r.dataset.bfEvent=s.type},(s,c)=>{
  if(s.type==='RECORD'){
   const row=c.r.querySelector('[data-bf-map-row="'+s.current.ancestorId+'"]');
   const slot=row.querySelector('code:nth-of-type('+s.ancestorPaths[s.current.ancestorId].length+')');
   flyChip(c,tt.nodes[B.key(s.current)].getBoundingClientRect(),slot,pathText(s.current),s.source==='P05'?'source-a':'source-b',-24);
  }

  if(s.type==='DEQUEUE'){c.pop(tg.nodes[s.current.ancestorId].querySelector('.kahn-node-visual'));c.pop(tt.nodes[B.key(s.current)].querySelector('.kahn-node-visual'));c.fly(c.bfQueueRect,tt.nodes[B.key(s.current)],pathText(s.current))}
  if(s.type==='EDGE')c.travel(tg.paths[s.edge.join('>')],true);
  if(s.type==='ENQUEUE'){const k=B.key(s.next);c.draw(tt.paths[k]);c.pop(tt.nodes[k].querySelector('.kahn-node-visual'));c.pop(c.r.querySelector('[data-bf-queue-key="'+k+'"]'))}
 },controllers);
 traceController.mode='P05';traceController.select=function(source){FGMotion.cancel();this.abort();this.mode=source;this.events=traces[source];this.cursor=0;tt=tree(this.r.querySelector('[data-bf-tree="trace"]'),source);buildMap(this.r,source);this.refresh();this.intro()};r.querySelectorAll('[data-bf-source]').forEach(b=>b.onclick=()=>traceController.select(b.dataset.bfSource));
 setupEvidenceTrace(document.getElementById('relationship-evidence-trace'),result,register,controllers);
 setupProjectFlow(document.getElementById('relationship-project-flow'),result,register,controllers);
 setupAncestorSets(document.getElementById('relationship-ancestor-sets'),result,register,controllers);
 setupIntersection(document.getElementById('relationship-intersection'),result,negative,register,controllers);
 r=document.getElementById('relationship-complexity');
 const messages=[
  'Hai lượt tìm ID vẫn tuyến tính theo số người. Chỉ mục ngược được dựng một lần cho cả hai lượt BFS.',
  'Tối đa 1 path 0 cạnh, 2 path một cạnh và 4 path hai cạnh từ mỗi nguồn.',
  'Cả phép giao, sort và gom path đều xử lý lượng dữ liệu bị chặn theo giả định hai cha mẹ.',
  'Lọc trên đồ thị gốc giúp kết quả giữ đúng thứ tự người và cạnh trong input.',
  'Quét đồ thị chi phối tổng thời gian. Hai lượt BFS và xử lý ID chung tốn thời gian hằng.'
 ];
 register(r,messages.map((message,phase)=>({message,phase})),(s,c)=>{
  c.r.querySelectorAll('[data-bf-cost]').forEach(n=>n.classList.toggle('is-current',Number(n.dataset.bfCost)===s.phase));
  c.r.querySelector('.bf-total-formula').classList.toggle('is-ready',s.phase===4);
  label(c.r,'[data-bf-cost-message]',s.message);
 },null,controllers);
 r=document.getElementById('relationship-memory');
 const siblingExample={
  persons:['X','Y','P1','P2','G1','G2','G3','G4'].map(id=>({id})),
  edges:[['P1','X'],['P2','X'],['P1','Y'],['P2','Y'],['G1','P1'],['G2','P1'],['G3','P2'],['G4','P2']]
 };
 r.querySelector('[data-bf-memory-slots]').innerHTML=['X','Y'].map((source,i)=>{
  const paths=B.makeTrace(source,siblingExample).at(-1).created;
  const rows=[paths.slice(0,1),paths.slice(1,3),paths.slice(3,5),paths.slice(5,7)];
  return '<div class="'+(i?'source-b':'source-a')+'"><b>'+source+' · '+paths.length+' path</b>'+
   rows.map(row=>'<code>'+row.map(pathText).join(' · ')+'</code>').join('')+'</div>';
 }).join('');
 register(r,[0,1,2].map(phase=>({phase})),(s,c)=>{
  c.r.querySelectorAll('[data-bf-memory]').forEach(n=>n.classList.toggle('is-current',Number(n.dataset.bfMemory)===s.phase));
 },null,controllers);
}
window.BFS_SECTION={initAll,graph,tree};
})();
