const path=require('node:path'),fs=require('node:fs/promises'),assert=require('node:assert/strict'),{pathToFileURL}=require('node:url');
(async()=>{
 const root=path.resolve(__dirname,'..'),pw=require(path.join(process.env.USERPROFILE,'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')),browser=await pw.chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 const ctx=await browser.newContext({viewport:{width:1920,height:1080},reducedMotion:'no-preference'});await ctx.setOffline(true);const p=await ctx.newPage(),report={checks:[],errors:[],samples:[],screenshots:[]};
 const ok=(v,m)=>{assert.ok(v,m);report.checks.push(m)};p.on('pageerror',e=>report.errors.push(e.message));
 await p.goto(pathToFileURL(path.join(root,'index.html')).href+'?slide=kahn-trace');await p.waitForFunction(()=>window.SectionV2?.controllers.has('kahn-trace'));await p.waitForTimeout(1200);
 await p.evaluate(()=>{const c=SectionV2.controllers.get('kahn-trace');c.reset();c.controls.querySelector('select').value='600';c.togglePlay()});
 await p.waitForFunction(()=>{const c=SectionV2.controllers.get('kahn-trace');return c.cursor===39&&!c.running},null,{timeout:60000});
 const state=await p.evaluate(()=>{const c=SectionV2.controllers.get('kahn-trace');return {order:c.state.topoOrder,node:c.map.nodes.P01.getAttribute('transform'),animations:c.animations.size,flights:c.flights.size,dots:document.querySelectorAll('.kx-dot').length}});
 assert.deepEqual(state.order,['P01','P02','P03','P04','P05','P06','P07','P08']);ok(state.node==='translate(95 350)'&&!state.animations&&!state.flights&&!state.dots,'Autoplay 40 bước hoàn tất thật, đợi xong cả morph cuối và dọn hiệu ứng');
 // Final transition remains pausable until its actual completion.
 await p.evaluate(()=>{const c=SectionV2.controllers.get('kahn-trace');c.reset();c.controls.querySelector('select').value='950';c.set(38,false);c.togglePlay()});
 await p.waitForFunction(()=>SectionV2.controllers.get('kahn-trace').cursor===39);await p.waitForTimeout(330);await p.locator('.fg-nav [data-v2-action="play"]').click();await p.waitForTimeout(50);
 const t=await p.locator('#kahn-trace [data-kahn-node="P05"]').getAttribute('transform');await p.waitForTimeout(250);
 ok(await p.locator('#kahn-trace [data-kahn-node="P05"]').getAttribute('transform')===t,'Pause trong morph cuối giữ tọa độ ổn định');
 await p.locator('.fg-nav [data-v2-action="play"]').click();await p.waitForFunction(()=>!SectionV2.controllers.get('kahn-trace').running);
 ok(await p.locator('#kahn-trace [data-kahn-node="P05"]').getAttribute('transform')==='translate(715 350)','Resume kết thúc đúng tọa độ, không khởi chạy lại từ đầu');
 // Every viewport: inspect relocation with labels folded away during travel.
 for(const [width,height] of [[1920,1080],[1440,900],[1366,768]]){
  await p.setViewportSize({width,height});await p.evaluate(()=>location.hash='#/'+([...document.querySelectorAll('.deck>.slide')].findIndex(s=>s.id==='kahn-motivation')+1));await p.waitForFunction(()=>document.querySelector('.deck>.is-active')?.id==='kahn-motivation');await p.waitForTimeout(1000);
  await p.evaluate(()=>{const c=SectionV2.controllers.get('kahn-motivation');c.reset();c.set(1,false);c.set(2,true)});await p.waitForTimeout(650);
  const sample=await p.locator('#kahn-motivation').evaluate(r=>({width:innerWidth,visibleLabels:[...r.querySelectorAll('.kx-person text')].filter(n=>Number(getComputedStyle(n).opacity)>.05).length,outerScaled:[...r.querySelectorAll('.kx-person')].some(n=>n.getAnimations().some(a=>a.effect.getKeyframes().some(f=>String(f.transform).includes('scale'))))}));
  report.samples.push(sample);ok(!sample.visibleLabels&&!sample.outerScaled,'Di chuyển bố cục '+width+': nhãn gấp lại, nhóm tọa độ không bị scale');
  const file=path.join(root,'qa/redesign-renders/layout-in-motion-'+width+'.png');await p.screenshot({path:file});report.screenshots.push(file);
  await p.waitForTimeout(1100);ok(await p.locator('#kahn-motivation [data-kahn-node="P05"] .kx-node-role').evaluate(n=>getComputedStyle(n).opacity==='1'&&n.textContent==='Bố · Ông'),'Nhãn đầy đủ trở lại khi ổn định '+width);
 }
 ok(!report.errors.length,'Không lỗi JS trong autoplay và Pause/Resume thật');report.passed=true;await fs.writeFile(path.join(__dirname,'kahn-playback-report.json'),JSON.stringify(report,null,2));await ctx.close();await browser.close();console.log(JSON.stringify({passed:true,checks:report.checks.length}));
})().catch(e=>{console.error(e);process.exit(1)});
