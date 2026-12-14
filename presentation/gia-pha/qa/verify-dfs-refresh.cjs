const fs=require('node:fs/promises'),path=require('node:path'),assert=require('node:assert/strict'),crypto=require('node:crypto'),{pathToFileURL}=require('node:url'),D=require('../dfs-data'),{makeTrace}=require('../dfs-trace');
function unmark(html,id){return html.replace(/<span data-math="([^"]+)"><\/span>/g,(_,tex)=>{
 let t=tex.replace(/\\mathcal\{O\}/g,'O').replace(/\\operatorname\{indeg\}/g,'indeg').replace(/\\mathrm\{greatDegree\}/g,'greatDegree').replace(/\\lvert V\\rvert/g,'|V|').replace(/\\lvert E\\rvert/g,'|E|').replace(/\\lvert\\mathrm\{level\}\\rvert/g,'|level|').replace(/\\lvert\\ell\\rvert/g,'|ℓ|').replace(/\\ell/g,'ℓ').replace(/\\ge /g,'≥').replace(/\\to /g,'→').replace(/\\cdots /g,'…');
 if(/^(D\s*=|greatDegree\s*=)/.test(t))t=t.replace(/-/g,'−');
 if(id==='kahn-complexity'&&/^[VEO]$/.test(t))return '<code>'+t+'</code>';
 return t;
})}
(async()=>{
 const root=path.resolve(__dirname,'..'),out=path.join(__dirname,'dfs-refresh-renders');await fs.mkdir(out,{recursive:true});
 const report={checks:[],layouts:[],errors:[],external:[],failed:[],screenshots:[]},ok=(v,m)=>{assert.ok(v,m);report.checks.push(m)};
 const m=JSON.parse(await fs.readFile(path.join(root,'slides-manifest.json'),'utf8'));ok(m.length===51,'Deck có 51 slide');
 const before=JSON.parse(await fs.readFile(path.join(__dirname,'preserved-pre-dfs-motion.json'),'utf8'));
 // This archive predates the revised opening and the adjusted transition into the model.
 const revisedOpening=['fg-motivation','fg-multihop','fg-input','fg-family-query','fg-common-query','chapter-graph-model','fg-model'];
 for(const [i,s] of before.entries()){
  if([...revisedOpening,'input-normalize-model','dfs-visited-proof','dfs-three-states','dfs-complexity','family-pipeline-overview','family-builder-method','family-builder-trace'].includes(s.id))continue;
  const raw=Buffer.from(unmark(await fs.readFile(path.join(root,'slides',s.id+'.html'),'utf8'),s.id));let hash=crypto.createHash('sha256').update(raw).digest('hex');
  if(hash!==s.sha256){const text=raw.toString('utf8').replace(/(<div class="xw-tag"><span class="dot"><\/span>)\d+ ·/,'$1'+(i+1)+' ·').replace(/(<div class="xw-footer">[\s\S]*?<span>[^<]*<\/span>\s*<span>)\d+ \/ \d+/,'$1'+(i+1)+' / 36');hash=crypto.createHash('sha256').update(text).digest('hex')}
  assert.equal(hash,s.sha256,'Preserved source '+s.id);
 }ok(true,'Các nguồn cũ giữ nội dung sau khi chuẩn hóa markup LaTeX và số thứ tự/footer');
 const t=makeTrace(D);assert.deepEqual(t.at(-1).cycle,['D','F','G','D']);
 for(const edge of ['C>B','F>E'])ok(t.some(s=>s.type==='SKIP'&&s.edge.join('>')===edge&&s.states[s.edge[1]]==='VISITED'),'Trace thực sự bỏ qua VISITED: '+edge);
 const pw=require(path.join(process.env.USERPROFILE,'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')),b=await pw.chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 const c=await b.newContext({viewport:{width:1920,height:1080},reducedMotion:'reduce'});await c.setOffline(true);const p=await c.newPage();p.on('pageerror',e=>report.errors.push(e.message));p.on('request',r=>{if(/^https?:/.test(r.url()))report.external.push(r.url())});p.on('requestfailed',r=>report.failed.push(r.url()));const url=pathToFileURL(path.join(root,'index.html')).href;
 await p.goto(url);await p.waitForFunction(()=>window.INPUT_SECTION_READY);await p.evaluate(()=>document.fonts.ready);
 async function go(id){await p.evaluate(id=>location.hash='#/'+([...document.querySelectorAll('.deck>.slide')].findIndex(s=>s.id===id)+1),id);await p.waitForFunction(id=>document.querySelector('.deck>.is-active')?.id===id,id);await p.waitForTimeout(75)}
 async function shot(id,tag){const file=path.join(out,id+'-'+(await p.viewportSize()).width+'-'+tag+'.png');await p.screenshot({path:file});report.screenshots.push(path.relative(root,file))}
 async function layout(id,tag){
  const x=await p.locator('#'+id).evaluate(r=>{const outer=r.getBoundingClientRect(),foot=r.querySelector('.xw-footer').getBoundingClientRect(),nav=document.querySelector('.fg-nav'),bad=[];
   const bottom=nav.getClientRects().length?Math.min(foot.top,nav.getBoundingClientRect().top):foot.top;
   for(const n of r.querySelectorAll('h2,h3,p,li,table,.df-outcomes,.df-note,.df-state-cards,.df-memory,.df-cycle-result,.df-proof-scene,.df-witness-scene,.df-algorithm-demo')){
    const q=n.getBoundingClientRect();if(q.width&&q.height&&(q.left<outer.left+35||q.right>outer.right-35||q.bottom>bottom-6))bad.push(n.textContent.slice(0,90));
   }
   for(const n of r.querySelectorAll('.df-node')){const box=n.querySelector('rect').getBBox();for(const text of n.querySelectorAll('text')){const q=text.getBBox();if(q.x<box.x+3||q.x+q.width>box.x+box.width-3)bad.push('Node label '+text.textContent)}}
   for(const n of r.querySelectorAll('td'))if(n.scrollWidth>n.clientWidth+1)bad.push('Cell overflow '+n.textContent);
   return {id:r.id,width:innerWidth,bad};
  });x.state=tag;report.layouts.push(x);await shot(id,tag);
 }
 const ids=['dfs-cycle-witness','dfs-complexity'];
 assert.equal(m[19].id,'dfs-three-states');
 assert.equal(m[20].id,'dfs-trace-cycle');
 assert.ok(!m.some(row=>['input-normalize-model','dfs-visited-proof'].includes(row.id)));
 for(const [alias,target] of [['input-normalize-model','input-pipeline-overview'],['dfs-visited-proof','dfs-three-states'],['dfs-three-states','dfs-three-states']]){
  await p.goto(url+'?slide='+alias);
  await p.waitForFunction(id=>window.INPUT_SECTION_READY&&document.querySelector('.deck>.is-active')?.id===id,target);
 }
 await p.keyboard.press('o');
 assert.equal(await p.locator('.overview.open .thumb').count(),51);
 await p.keyboard.press('o');
 for(const [width,height] of [[1920,1080],[1440,900],[1366,768]]){
  await p.setViewportSize({width,height});
  await go('dfs-three-states');
  await layout('dfs-three-states','overview');
  const summary=p.locator('#dfs-three-states');
  assert.equal(await summary.locator('.df-step').count(),4);
  assert.equal(await summary.locator('.df-branch-card').count(),3);
  assert.equal(await summary.locator('.df-outcomes > div:visible').count(),2);
  assert.equal(await summary.locator('.katex').count(),3);
  assert.equal(await summary.locator('.v2-controls').count(),0);
  for(const id of ids){await go(id);const len=await p.evaluate(id=>SectionV2.controllers.get(id).events.length,id);for(const i of [...new Set([0,Math.floor(len/2),len-1])]){await p.evaluate(({id,i})=>SectionV2.controllers.get(id).set(i,false),{id,i});await layout(id,String(i))}}
  await go('dfs-trace-cycle');for(const mode of ['cycle','dag']){await p.evaluate(mode=>{const c=SectionV2.controllers.get('dfs-trace-cycle');c.select(mode);c.finish()},mode);await layout('dfs-trace-cycle',mode)}
 }
 await go('dfs-cycle-witness');const states=await p.evaluate(()=>{const c=SectionV2.controllers.get('dfs-cycle-witness');return c.events.map((s,i)=>{c.set(i,false);return {work:s.work,out:s.out,real:[...c.r.querySelectorAll('[data-df-real-stack] span')].map(n=>n.textContent)}})});
 assert.deepEqual(states.map(x=>x.work.length),[4,4,3,2,1,1,1]);assert.deepEqual(states.at(-1).out,['D','F','G','D']);ok(states.every(x=>x.real.join(',')==='A,D,F,G'),'Pop G/F/D trên bản sao; activePath thật không bị thay đổi và A nằm ngoài witness');
 await c.close();
 const mc=await b.newContext({viewport:{width:1920,height:1080},reducedMotion:'no-preference'});await mc.setOffline(true);const mp=await mc.newPage();mp.on('pageerror',e=>report.errors.push(e.message));await mp.goto(url+'?slide=dfs-trace-cycle');await mp.waitForFunction(()=>window.INPUT_SECTION_READY);await mp.waitForTimeout(160);
 const initial=await mp.locator('#dfs-trace-cycle').evaluate(r=>{const animated=(n,key)=>n.getAnimations().some(a=>a.effect.getKeyframes().some(f=>key in f));return {nodes:[...r.querySelectorAll('.v2-dfs-node-visual')].filter(n=>animated(n,'transform')).length,edges:[...r.querySelectorAll('.v2-dfs-edge')].filter(n=>animated(n,'strokeDashoffset')).length}});
 ok(initial.nodes===9&&initial.edges===11,'Mô phỏng DFS: chín node pop và mười một cạnh draw khi mở slide');
 await mp.waitForTimeout(1300);await mp.evaluate(()=>SectionV2.controllers.get('dfs-trace-cycle').set(1));
 const transform=await mp.locator('#dfs-trace-cycle [data-v2-node="A"]').getAttribute('transform');await mp.waitForTimeout(190);
 ok(await mp.locator('#dfs-trace-cycle [data-v2-node="A"]').getAttribute('transform')===transform,'Hiệu ứng visit cũ giữ translate của node A');
 await mp.goto(url+'?slide=dfs-cycle-witness');await mp.waitForFunction(()=>window.INPUT_SECTION_READY);await mp.waitForTimeout(1500);
 await mp.evaluate(()=>{const c=SectionV2.controllers.get('dfs-cycle-witness');c.set(1,false);c.set(2,true)});await mp.waitForTimeout(90);
 ok(await mp.locator('.df-pop-flight').count()===1,'Pop bản sao có chip rời stack');
 await mp.evaluate(()=>{const c=SectionV2.controllers.get('dfs-cycle-witness');c.togglePlay();c.togglePlay()});const frame=await mp.locator('.df-pop-flight').evaluate(n=>getComputedStyle(n).transform);await mp.waitForTimeout(180);
 ok(await mp.locator('.df-pop-flight').evaluate(n=>getComputedStyle(n).transform)===frame,'Pause dừng được hiệu ứng pop mới');
 await mp.keyboard.press('h');
 await mp.locator('.fg-nav [data-v2-action="reset"]').click();ok(await mp.locator('.df-pop-flight').count()===0,'Reset dọn chip pop và phục hồi stack');
 await mp.evaluate(()=>{const c=SectionV2.controllers.get('dfs-cycle-witness');c.set(1,false);c.togglePlay()});await mp.waitForTimeout(100);await mp.evaluate(()=>location.hash='#/1');await mp.waitForTimeout(1700);
 ok(await mp.evaluate(()=>SectionV2.controllers.get('dfs-cycle-witness').cursor===1)&&await mp.locator('.df-pop-flight,.kx-dot,.fg-flow-dot').count()===0,'Rời slide hủy lượt phát, không có callback/particle cũ');
 await mc.close();report.layoutIssues=report.layouts.filter(s=>s.bad.length);report.passed=!report.layoutIssues.length&&!report.errors.length&&!report.external.length&&!report.failed.length;
 await fs.writeFile(path.join(__dirname,'dfs-refresh-report.json'),JSON.stringify(report,null,2));await b.close();console.log(JSON.stringify({checks:report.checks.length,layoutIssues:report.layoutIssues,errors:report.errors,screenshots:report.screenshots.length},null,2));assert.ok(report.passed);
})().catch(e=>{console.error(e);process.exit(1)});
