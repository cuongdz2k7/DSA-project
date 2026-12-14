const fs=require('node:fs/promises'),path=require('node:path'),assert=require('node:assert/strict'),{pathToFileURL}=require('node:url');
(async()=>{
 const root=path.resolve(__dirname,'..'),pw=require(path.join(process.env.USERPROFILE,'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright'));
 const browser=await pw.chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 const context=await browser.newContext({viewport:{width:1920,height:1080},reducedMotion:'no-preference'});await context.setOffline(true);
 const p=await context.newPage(),report={errors:[],external:[],checks:[],formulas:[],tableMotion:[],screenshots:[]};
 p.on('pageerror',e=>report.errors.push(e.message));p.on('request',r=>{if(/^https?:/.test(r.url()))report.external.push(r.url())});
 await p.addInitScript(()=>{window.__tableFx=[];const animate=Element.prototype.animate;Element.prototype.animate=function(frames,opt){const fixed='table,thead,tbody,tr,td,th,.kx-indeg,.fv-level-panel,.v2-states,.v2-inspector,.v2-input,.fv-label-mappings';if(this.matches(fixed))window.__tableFx.push({tag:this.tagName,cls:this.className,frames});return animate.call(this,frames,opt)}});
 await p.goto(pathToFileURL(path.join(root,'index.html')).href);await p.waitForFunction(()=>window.INPUT_SECTION_READY);
 const initial=await p.evaluate(()=>[...document.querySelectorAll('.deck [data-math]')].map(n=>({tex:n.dataset.math,rendered:!!n.querySelector('.katex'),error:!!n.querySelector('.katex-error')})));
 assert(initial.length>50);assert(initial.every(n=>n.rendered&&!n.error));report.checks.push('All '+initial.length+' initial formulas render through local KaTeX');
 await p.evaluate(()=>{const e=document.querySelector('#fg-family-query .fg-takeaway')||document.querySelector('#fg-family-query p');window.__savedMathText=e.innerHTML;e.textContent='Minh họa kiểm định: k = 3 và O(|V| + |E|)';window.__mathProbe=e});await p.waitForTimeout(70);assert.equal(await p.evaluate(()=>window.__mathProbe.querySelectorAll('.katex').length),2);await p.evaluate(()=>{window.__mathProbe.innerHTML=window.__savedMathText});report.checks.push('Dynamic prose in the opening section is also rendered without replaying motion');
 const manifest=JSON.parse(await fs.readFile(path.join(root,'slides-manifest.json'),'utf8'));
 assert.equal(manifest[21].id,'dfs-trace-cycle');report.checks.push('Original dual-mode DFS trace remains slide 22');
 for(const s of manifest){
  await p.evaluate(id=>{const slides=[...document.querySelectorAll('.deck>.slide')];location.hash='#/'+(slides.findIndex(s=>s.id===id)+1)},s.id);await p.waitForTimeout(40);
  const result=await p.evaluate(id=>{const c=SectionV2.controllers.get(id),r=document.getElementById(id),problems=[];if(c)for(let i=0;i<c.events.length;i++){c.set(i,false);for(const n of r.querySelectorAll('[data-math]'))if(!n.querySelector('.katex')||n.querySelector('.katex-error'))problems.push({i,tex:n.dataset.math})}const w=document.createTreeWalker(r,NodeFilter.SHOW_TEXT);while(w.nextNode()){const n=w.currentNode;if(n.parentElement.closest('[data-math],.katex,pre,svg,script,style,button'))continue;if(n.parentElement.closest('code')&&/[A-Z]+_[A-Z]+/.test(n.data))continue;if(FGMath.fragments(n.data).some(x=>x.math))problems.push({unrendered:n.data})}return {id,states:c?.events.length||1,count:r.querySelectorAll('[data-math]').length,problems}},s.id);
  assert.deepEqual(result.problems,[]);report.formulas.push(result);
 }
 for(const id of ['kahn-trace','family-builder-trace','family-label-rules','family-label-trace','dfs-trace-cycle']){
  await p.evaluate(id=>location.hash='#/'+([...document.querySelectorAll('.deck>.slide')].findIndex(s=>s.id===id)+1),id);await p.waitForTimeout(2300);
  const result=await p.evaluate(id=>{const c=SectionV2.controllers.get(id);c.reset();for(const a of document.getElementById(id).getAnimations({subtree:true}))a.cancel();window.__tableFx=[];for(let i=1;i<c.events.length;i++)c.set(i,true);return {id,events:c.events.length,tableFx:window.__tableFx}},id);
  assert.deepEqual(result.tableFx,[],id+' must not replay table animation after steps');report.tableMotion.push(result);
 }
 report.checks.push('Every controller snapshot renders formulas; five table-based traces have no repeated table effects');
 const screens=path.join(root,'qa/math-static-renders');await fs.mkdir(screens,{recursive:true});
 for(const [width,height] of [[1920,1080],[1440,900],[1366,768]]){await p.setViewportSize({width,height});for(const id of ['dfs-three-states','dfs-complexity','kahn-complexity','family-builder-method','family-label-rules']){
  await p.evaluate(id=>{location.hash='#/'+([...document.querySelectorAll('.deck>.slide')].findIndex(s=>s.id===id)+1);SectionV2.controllers.get(id)?.finish()},id);await p.waitForTimeout(2100);const file=path.join(screens,id+'-'+width+'.png');await p.screenshot({path:file});report.screenshots.push(path.relative(root,file));
  const bad=await p.locator('#'+id+' [data-math]').evaluateAll(ns=>ns.filter(n=>{if(n.closest('svg'))return false;const q=n.getBoundingClientRect(),r=n.closest('.slide').getBoundingClientRect();const cell=n.closest('td,th');return q.right>r.right-20||q.left<r.left+20||(cell&&cell.scrollWidth>cell.clientWidth+2)}).map(n=>n.dataset.math));assert.deepEqual(bad,[],id+' mathematical layout');if(id==='kahn-complexity')assert.equal(await p.locator('.kx-memory-ledger .katex span').evaluateAll(ns=>ns.some(n=>parseFloat(getComputedStyle(n).paddingLeft)>0)),false,'Card padding must not leak into KaTeX glyph spans');
 }}
 assert.deepEqual(report.errors,[]);assert.deepEqual(report.external,[]);report.passed=true;
 await fs.writeFile(path.join(root,'qa/math-static-report.json'),JSON.stringify(report,null,2));await browser.close();console.log(JSON.stringify({passed:true,initialFormulas:initial.length,states:report.formulas.reduce((n,s)=>n+s.states,0),stableTables:report.tableMotion.length,screenshots:report.screenshots.length,errors:report.errors}));
})().catch(e=>{console.error(e);process.exit(1)});
