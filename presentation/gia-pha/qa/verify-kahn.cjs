const fs=require('node:fs/promises'),path=require('node:path'),assert=require('node:assert/strict'),crypto=require('node:crypto'),{pathToFileURL}=require('node:url');
const D=require('../kahn-data');
async function run(){
 const root=path.resolve(__dirname,'..'),out=path.join(__dirname,'redesign-renders');await fs.mkdir(out,{recursive:true});
 const report={checks:[],layouts:[],errors:[],external:[],failed:[],screenshots:[],motionSamples:[]},ok=(x,m)=>{assert.ok(x,m);report.checks.push(m)};
 const manifest=JSON.parse(await fs.readFile(path.join(root,'slides-manifest.json'),'utf8'));
 ok(manifest.length===51,'Deck có 51 slide');
 const preserved=JSON.parse(await fs.readFile(path.join(__dirname,'preserved-22-redesign.json'),'utf8'));
 for(const [i,s] of preserved.entries()){if(['input-normalize-model','dfs-visited-proof'].includes(s.id))continue;assert.ok(manifest.some(row=>row.id===s.id));if(s.id==='dfs-three-states')continue;assert.equal(crypto.createHash('sha256').update(await fs.readFile(path.join(root,'slides',s.id+'.html'))).digest('hex'),s.sha256)}
 ok(true,'Giữ ID gốc và SHA256 nguồn ngoài slide lý thuyết DFS được yêu cầu thay');
 const events=D.makeTrace(),removed=events.filter(e=>e.type==='REMOVE'),expected=[['P02','P03','P04'],['P03','P04','P05'],['P04','P05'],['P05','P06'],['P06'],['P07'],['P08'],[]];
 assert.deepEqual(events[1].queue,D.ids.slice(0,4));removed.forEach((e,i)=>{assert.deepEqual(e.queue,expected[i]);assert.deepEqual(e.topoOrder,D.ids.slice(0,i+1))});
 for(const [i,e] of events.entries()){
  const counts=Object.fromEntries(D.ids.map(id=>[id,0]));D.edges.filter(edge=>!e.removedEdges.includes(edge.join('>'))).forEach(([,c])=>counts[c]++);assert.deepEqual(e.indeg,counts);
  if(e.type==='UPDATE'){const p=events[i-1];assert.equal(p.type,'EDGE');assert.equal(e.indeg[e.edge[1]],p.indeg[e.edge[1]]-1)}
  if(e.type==='ENQUEUE'){assert.equal(e.indeg[e.enqueued],0);assert.equal(e.queue.at(-1),e.enqueued)}
  if(e.type==='TAKE'){assert.equal(events[i-1].queue[0],e.current);assert.equal(e.topoOrder.at(-1),e.current)}
 }
 assert.deepEqual(events.at(-1).topoOrder,D.ids);assert.equal(events.at(-2).type,'COMPLETE');assert.deepEqual(D.relationLevels.P05,[1,2]);assert.equal(events.length,40);
 ok(true,'40 sự kiện: FIFO, mọi indeg, EDGE trước UPDATE, enqueue đúng lúc 0, kết quả P01–P08');
 const levels=Object.fromEntries(D.ids.map(id=>[id,new Set()]));function collect(id,depth){levels[id].add(depth);for(const [parent,child] of D.edges)if(child===id)collect(parent,depth+1)}collect('P08',0);
 for(const id of D.ids)assert.deepEqual(D.relationLevels[id],[...levels[id]].sort((a,b)=>a-b));
 ok(true,'Giữ đủ mọi mức từ tất cả đường tới P08, gồm P01/P02 [2,3] và P05 [1,2]');
 
 const pw=require(path.join(process.env.USERPROFILE,'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')),browser=await pw.chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 report.browser=await browser.version();const url=pathToFileURL(path.join(root,'index.html')).href,ids=['kahn-motivation','topo-definition','kahn-preparation','kahn-explainer','kahn-trace','kahn-complexity','kahn-family-tree'];
 async function open(motion){const ctx=await browser.newContext({viewport:{width:1920,height:1080},reducedMotion:motion});await ctx.setOffline(true);const p=await ctx.newPage();p.on('pageerror',e=>report.errors.push(e.message));p.on('requestfailed',r=>report.failed.push(r.url()));p.on('request',r=>{if(/^https?:/.test(r.url()))report.external.push(r.url())});await p.goto(url);await p.waitForFunction(()=>window.INPUT_SECTION_READY&&window.SectionV2?.controllers.has('kahn-family-tree'));await p.evaluate(()=>document.fonts.ready);return{ctx,p}}
 async function go(p,id){await p.evaluate(id=>{location.hash='#/'+([...document.querySelectorAll('.deck>.slide')].findIndex(s=>s.id===id)+1)},id);await p.waitForFunction(id=>document.querySelector('.deck>.slide.is-active')?.id===id,id);await p.waitForTimeout(90)}
 async function call(p,id,fn,arg){return p.evaluate(({id,fn,arg})=>{const c=SectionV2.controllers.get(id);return c[fn](arg)}, {id,fn,arg})}
 async function shot(p,name){const file=path.join(out,name+'.png');await p.screenshot({path:file});report.screenshots.push(path.relative(root,file).replaceAll('\\','/'))}
 async function layout(p,id){
  const sample=await p.locator('#'+id).evaluate(s=>{
   const foot=s.querySelector('.xw-footer').getBoundingClientRect(),bounds=s.getBoundingClientRect(),bad=[],nav=document.querySelector('.fg-nav').getBoundingClientRect();
   for(const el of s.querySelectorAll('h2,h3,p,li,table,.kx-order-band,.kx-memory-ledger,.kx-scene-wrap,.kx-definition')){const b=el.getBoundingClientRect();if(b.width&&b.height&&(b.left<bounds.left+35||b.right>bounds.right-35||b.bottom>Math.min(foot.top,nav.top)-5))bad.push({text:el.textContent.slice(0,60),bottom:b.bottom,limit:Math.min(foot.top,nav.top)})}
   for(const n of s.querySelectorAll('.kx-person')){const box=n.querySelector('rect').getBBox();for(const t of n.querySelectorAll('.kx-node-id,.kx-node-gender,.kx-node-role')){const b=t.getBBox();if(b.x<box.x+4||b.x+b.width>box.x+box.width-4)bad.push({text:'Node label exceeds box: '+t.textContent})}}
   return{id:s.id,viewport:[innerWidth,innerHeight],bad};
  });report.layouts.push(sample);
 }
 const {ctx,p}=await open('reduce');
 for(const [width,height] of [[1920,1080],[1440,900],[1366,768]]){
  await p.setViewportSize({width,height});
  for(const id of ids){await go(p,id);const count=await p.evaluate(id=>SectionV2.controllers.get(id).events.length,id);for(const cursor of [...new Set([0,Math.floor(count/2),count-1])]){await p.evaluate(({id,cursor})=>SectionV2.controllers.get(id).set(cursor,false),{id,cursor});await layout(p,id);await shot(p,id+'-'+width+'-'+cursor)}
   ok(await p.locator('#fg-v2-control-slot .v2-controls').count()===1,'Một dock chung '+id+' '+width);
  }
 }
 await p.setViewportSize({width:1920,height:1080});await go(p,'kahn-trace');
 for(let i=0;i<events.length;i++){
  await p.evaluate(i=>SectionV2.controllers.get('kahn-trace').set(i,false),i);
  const actual=await p.evaluate(()=>{
   const c=SectionV2.controllers.get('kahn-trace'),r=c.r;
   return{queue:[...r.querySelectorAll('[data-trace-queue] [data-id]')].map(n=>n.dataset.id),order:[...r.querySelectorAll('[data-trace-order] [data-id]')].map(n=>n.dataset.id),indeg:Object.fromEntries([...r.querySelectorAll('[data-indeg-person]')].map(n=>[n.dataset.indegPerson,Number(n.querySelector('.kx-value').textContent)])),visible:[...r.querySelectorAll('[data-kahn-node]')].filter(n=>Number(n.style.opacity)>0).map(n=>n.dataset.kahnNode),edges:[...r.querySelectorAll('[data-kahn-edge]')].filter(n=>Number(n.style.opacity)>0).map(n=>n.dataset.kahnEdge)};
  });
  assert.deepEqual(actual.queue,events[i].queue);assert.deepEqual(actual.order,events[i].topoOrder);assert.deepEqual(actual.indeg,events[i].indeg);
  assert.equal(actual.visible.length,events[i].layout==='topo'?8:8-events[i].processed.length);assert.equal(actual.edges.length,events[i].layout==='topo'?8:8-events[i].removedEdges.length);
 }
 ok(true,'40 DOM snapshots đồng bộ graph, indeg, Q, topoOrder; kết quả giữ đúng 8 node/8 cạnh');
 const routes=await p.evaluate(()=>{
  const c=SectionV2.controllers.get('kahn-trace');c.reset();const sc=c.map,bad=[];
  for(const [key,edge] of Object.entries(sc.paths)){const L=edge.getTotalLength();for(let i=3;i<98;i++){const pt=edge.getPointAtLength(L*i/100);for(const [id,[x,y]] of Object.entries(KahnData.scattered))if(!key.split('>').includes(id)&&Math.abs(pt.x-x)<80&&Math.abs(pt.y-y)<52){bad.push(key+' intersects '+id);break}}}
  return [...new Set(bad)];
 });ok(!routes.length,'Cạnh đồ thị rải tự do tránh toàn bộ node không liên quan: '+routes.join(','));
 await go(p,'kahn-family-tree');await call(p,'kahn-family-tree','finish');
 ok(await p.locator('#kahn-family-tree [data-kahn-node="P05"]').count()===1&&await p.locator('#kahn-family-tree [data-kahn-node="P05"] .kx-node-role').textContent()==='Bố · Ông','P05 một node, giữ Bố và Ông ở +2');
 ok(await p.locator('.kx-dot,.kx-flight,.v2-fx').count()===0,'Reduced motion không tạo hạt hoặc di chuyển');
 await ctx.close();
 const {ctx:mc,p:mp}=await open('no-preference');await go(mp,'kahn-trace');await mp.waitForTimeout(1100);
 const edgeIndex=events.findIndex(e=>e.type==='EDGE'),takeIndex=edgeIndex-1,completeIndex=events.findIndex(e=>e.type==='COMPLETE');
 await call(mp,'kahn-trace','reset');await mp.evaluate(i=>SectionV2.controllers.get('kahn-trace').set(i,true),takeIndex);await mp.waitForTimeout(80);
 const outer=await mp.locator('#kahn-trace [data-kahn-node="P01"]').evaluate(n=>({transform:n.getAttribute('transform'),css:getComputedStyle(n).transform,animations:n.getAnimations().length,inner:n.querySelector('.kahn-node-visual').getAnimations().length}));
 ok(outer.transform==='translate(140 110)'&&outer.animations===0&&outer.inner>0,'TAKE: translate nhóm ngoài giữ nguyên, pop chỉ trên visual bên trong');
 await mp.waitForTimeout(180);ok(await mp.locator('#kahn-trace [data-kahn-node="P01"]').getAttribute('transform')===outer.transform,'Giữa pop node không đổi tọa độ');
 await mp.evaluate(i=>SectionV2.controllers.get('kahn-trace').set(i,true),edgeIndex);await mp.waitForTimeout(90);
 const a=await mp.locator('#kahn-trace .kx-dot').evaluate(n=>[+n.getAttribute('cx'),+n.getAttribute('cy')]);await mp.waitForTimeout(150);const b=await mp.locator('#kahn-trace .kx-dot').evaluate(n=>[+n.getAttribute('cx'),+n.getAttribute('cy')]);
 ok(Math.hypot(b[0]-a[0],b[1]-a[1])>15,'Điểm sáng tiến theo cạnh thật trước khi cập nhật indeg');
 ok(await mp.locator('#kahn-trace [data-indeg-person="P05"] .kx-value').textContent()==='2','EDGE chưa giảm indeg sớm');
 report.motionSamples.push({type:'EDGE',a,b});await shot(mp,'edge-travel-mid');
 // Pause while the travel tween is active, resume the same event.
 await mp.evaluate(()=>{const c=SectionV2.controllers.get('kahn-trace');c.togglePlay();c.togglePlay()});
 const paused=await mp.locator('#kahn-trace .kx-dot').evaluate(n=>[+n.getAttribute('cx'),+n.getAttribute('cy')]);await mp.waitForTimeout(220);
 const still=await mp.locator('#kahn-trace .kx-dot').evaluate(n=>[+n.getAttribute('cx'),+n.getAttribute('cy')]);
 ok(Math.hypot(paused[0]-still[0],paused[1]-still[1])<.1,'Pause giữ nguyên điểm sáng và snapshot giữa hiệu ứng');
 await call(mp,'kahn-trace','togglePlay');await mp.waitForTimeout(180);
 ok(await mp.evaluate(()=>SectionV2.controllers.get('kahn-trace').running),'Resume tiếp tục lượt đang chạy');
 await call(mp,'kahn-trace','abort');await mp.evaluate(i=>SectionV2.controllers.get('kahn-trace').set(i,true),edgeIndex+1);await mp.waitForTimeout(70);
 ok(await mp.locator('#kahn-trace [data-indeg-person="P05"] .kx-value').textContent()==='1','UPDATE mới giảm indeg 2 → 1');await shot(mp,'indeg-update-mid');
 await call(mp,'kahn-trace','reset');await mp.evaluate(i=>SectionV2.controllers.get('kahn-trace').set(i,false),completeIndex-1);
 ok(await mp.locator('.v2-fx').count()===0,'Chưa COMPLETE không confetti');
 await mp.locator('.fg-nav [data-v2-action="next"]').click();ok(await mp.locator('.v2-fx canvas').count()===1,'COMPLETE phát đúng một confetti');
 await mp.waitForTimeout(180);await shot(mp,'complete-confetti');await mp.locator('.fg-nav [data-v2-action="prev"]').click();await mp.locator('.fg-nav [data-v2-action="next"]').click();
 ok(await mp.locator('.v2-fx').count()===0,'Previous rồi Next không phát lại confetti');
 await mp.locator('[data-motion="finish"]').click();ok(await mp.locator('.v2-fx,.kx-dot,.kx-flight').count()===0,'Hiện đầy đủ dọn mọi hiệu ứng và không confetti');
 await call(mp,'kahn-trace','reset');await mp.evaluate(i=>SectionV2.controllers.get('kahn-trace').set(i,false),completeIndex);await mp.locator('.fg-nav [data-v2-action="next"]').click();await mp.waitForTimeout(250);
 const mid=await mp.locator('#kahn-trace [data-kahn-node="P01"]').getAttribute('transform');await shot(mp,'restore-topo-mid');
 ok(mid!== 'translate(140 110)'&&mid!=='translate(95 350)','Khôi phục topo có chuyển động thực giữa hai bố cục');
 await mp.waitForTimeout(1500);ok(await mp.locator('#kahn-trace [data-kahn-node="P01"]').getAttribute('transform')==='translate(95 350)','Morph kết thúc đúng tọa độ topo');
 await call(mp,'kahn-trace','reset');await call(mp,'kahn-trace','togglePlay');await mp.waitForTimeout(160);await go(mp,'topo-definition');await mp.waitForTimeout(1900);
 ok(await mp.evaluate(()=>SectionV2.controllers.get('kahn-trace').cursor===0&&!SectionV2.controllers.get('kahn-trace').running),'Rời slide hủy autoplay cũ');
 ok(await mp.locator('.kx-flight,.kx-dot,.v2-fx').count()===0,'Không sót overlay sau rời slide');
 await go(mp,'kahn-motivation');await call(mp,'kahn-motivation','reset');await mp.evaluate(()=>SectionV2.controllers.get('kahn-motivation').set(1,false));await mp.locator('.fg-nav [data-v2-action="next"]').click();await mp.waitForTimeout(330);await shot(mp,'motivation-layout-mid');await mp.locator('.fg-nav [data-v2-action="reset"]').click();await mp.waitForTimeout(1200);
 ok(await mp.locator('#kahn-motivation [data-kahn-node="P01"]').getAttribute('transform')==='translate(140 110)','Reset giữa morph khôi phục tọa độ, callback cũ không ghi đè');
 // Rapid Next/Previous settles at requested snapshot.
 await go(mp,'kahn-trace');await call(mp,'kahn-trace','reset');
 await mp.evaluate(()=>{const c=SectionV2.controllers.get('kahn-trace');for(let i=1;i<16;i++)c.set(i,true);FGMotion.cancel();c.set(4,false)});await mp.waitForTimeout(1000);
 ok(await mp.evaluate(()=>SectionV2.controllers.get('kahn-trace').cursor===4)&&await mp.locator('.kx-dot,.kx-flight').count()===0,'Thao tác nhanh không sót tween/token hay đổi snapshot muộn');
 await mc.close();ok(!report.errors.length&&!report.external.length&&!report.failed.length,'Chrome offline: không lỗi JS, asset thiếu hoặc request ngoài');
 report.layoutIssues=report.layouts.filter(s=>s.bad.length);ok(!report.layoutIssues.length,'63 trạng thái/render: không tràn nội dung, nhãn node hoặc chồng dock ở ba kích thước');
 report.passed=true;await fs.writeFile(path.join(__dirname,'kahn-report.json'),JSON.stringify(report,null,2));await browser.close();console.log(JSON.stringify({passed:true,checks:report.checks.length,traceEvents:events.length,renders:report.screenshots.length}));
}
run().catch(e=>{console.error(e);process.exit(1)});
