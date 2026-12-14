const fs=require('node:fs/promises'),path=require('node:path'),{pathToFileURL}=require('node:url');
const nodes='.bf-person,.bf-path-node,.bf-flow-node,.fg-node:not(.fg-ghost),.v2-dfs-node,.v2-gender-node,[data-flow-node],.v2-gate,[data-norm-node],.kx-person,.df-node';
const edges='.bf-edge,.bf-tree-edge,.bf-flow-edge,.fg-edge,.v2-link,.v2-gate-wire,.v2-dfs-edge,.v2-gender-edge,[data-wire],.kx-edge,.kx-mini-edge,.df-edge,.v2-proof-path,.v2-proof-back';
const cards='.bf-stage,.bf-method-status,.bf-trace-heading,.bf-evidence-header,.bf-card,.bf-route-card,.bf-code-map,.bf-note,.bf-query,.bf-metrics>div,.bf-steps>li,.bf-map-panel,.bf-queue-band,.bf-result-path,.bf-count-rows>article,.bf-equation,.bf-cost-table tbody tr,.dp-direction-card,.dp-small-note,.dp-order-strip,.dp-trace-topo,.dp-equation,.df-branch-card,.xw-card,.v2-point,.v2-state,.v2-columns>div,.v2-input,.v2-inspector,.v2-rule,.v2-gender-inspector,.kx-rule,.kx-glossary>article,.kx-loop-example,.kx-ordered-steps>li,.kx-indeg,.kx-cost-table tbody tr,.kx-sum-proof,.kx-memory-ledger,.kx-order-band,.fv-pipeline>li,.fv-method-notes>ul,.fv-level-panel,.fv-label-mappings>div,.fv-message,.df-note,.df-step,.df-cost-table tbody tr,.df-proof-step,.df-state-cards article,.df-memory>div,.df-cycle-result,.fv-label-matrix tbody tr,.fv-mini-steps span,.df-stack>.df-chip,.v2-stack>span';
(async()=>{
 const root=path.resolve(__dirname,'..'),pw=require(path.join(process.env.USERPROFILE,'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')),browser=await pw.chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 const c=await browser.newContext({viewport:{width:1920,height:1080},reducedMotion:'no-preference'});await c.setOffline(true);const p=await c.newPage(),errors=[];
 p.on('pageerror',e=>errors.push(e.message));
 await p.addInitScript(()=>{window.__fx=[];const original=Element.prototype.animate;Element.prototype.animate=function(frames,options){window.__fx.push({el:this,frames});return original.call(this,frames,options)}});
 await p.goto(pathToFileURL(path.join(root,'index.html')).href);await p.waitForFunction(()=>window.INPUT_SECTION_READY);
 const manifest=JSON.parse(await fs.readFile(path.join(root,'slides-manifest.json'),'utf8')),inventory=[];
 await p.evaluate(()=>location.hash='#/'+document.querySelectorAll('.deck>.slide').length);await p.waitForTimeout(100);
 for(const [i,s] of manifest.entries()){
  await p.evaluate(()=>window.__fx=[]);await p.evaluate(n=>location.hash='#/'+n,i+1);await p.waitForTimeout(140);
  const row=await p.locator('.deck>.is-active').evaluate((r,{nodes,edges,cards})=>{
   const visible=e=>{if(!e.getClientRects().length)return false;for(let n=e;n&&n!==r.parentNode;n=n.parentElement){const s=getComputedStyle(n);if(s.display==='none'||s.visibility==='hidden'||Number(s.opacity)<.02)return false}return true};
   const hasMotion=e=>{for(let n=e;n&&n!==r;n=n.parentElement){if(window.__fx.some(x=>(x.el===n||e.contains(x.el))&&x.frames.some(f=>'transform'in f||'opacity'in f||'strokeDashoffset'in f)))return true;if(n.getAnimations().some(a=>a.effect.getKeyframes().some(f=>'transform'in f||'opacity'in f||'strokeDashoffset'in f)))return true}return false};
   const out={id:r.id};for(const [type,selector] of Object.entries({nodes,edges,cards})){const ns=[...r.querySelectorAll(selector)].filter(visible);out[type]={total:ns.length,missing:ns.filter(n=>!hasMotion(n)).map(n=>({tag:n.tagName,cls:String(n.className.baseVal||n.className),label:n.getAttribute('data-v2-node')||n.getAttribute('data-kahn-node')||n.textContent.slice(0,45)}))}}return out;
  },{nodes,edges,cards});inventory.push(row);
 }
 const before=process.argv.includes('--baseline');const report={inventory,errors,missing:inventory.flatMap(s=>Object.entries(s).filter(([k])=>k!=='id').flatMap(([type,v])=>v.missing.map(x=>({id:s.id,type,...x}))))};
 await fs.writeFile(path.join(root,'qa/motion-coverage-'+(before?'before':'after')+'.json'),JSON.stringify(report,null,2));await browser.close();console.log(JSON.stringify({slides:inventory.length,errors,missing:report.missing.length,bySlide:inventory.filter(s=>Object.values(s).some(v=>v?.missing?.length)).map(s=>({id:s.id,n:s.nodes.missing.length,e:s.edges.missing.length,c:s.cards.missing.length}))}));
 if(!before&&(errors.length||report.missing.length))process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
