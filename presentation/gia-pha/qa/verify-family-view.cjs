const fs=require('node:fs/promises'),path=require('node:path'),assert=require('node:assert/strict'),{pathToFileURL}=require('node:url'),D=require('../kahn-data'),F=require('../family-view-data');
(async()=>{
 const root=path.resolve(__dirname,'..'),out=path.join(__dirname,'family-view-renders');await fs.mkdir(out,{recursive:true});
 const report={checks:[],layouts:[],screenshots:[],errors:[],failed:[],external:[]},ok=(v,m)=>{assert.ok(v,m);report.checks.push(m)};
 // Independent route enumeration validates the compressed state traversal.
 for(const [mode,q] of Object.entries(F.queries)){
  const levels={[q.target]:new Set([0])},selected=new Set();
  for(const dir of q.direction==='BOTH'?['ANCESTORS','DESCENDANTS']:[q.direction]){
   const sign=dir==='ANCESTORS'?1:-1;
   function walk(id,l){if(Math.abs(l)===q.k-1)return;for(const e of D.edges.filter(e=>sign===1?e[1]===id:e[0]===id)){const next=sign===1?e[0]:e[1];selected.add(e.join('>'));(levels[next]??=new Set()).add(l+sign);walk(next,l+sign)}}walk(q.target,0);
  }
  const result=F.buildTrace(mode).at(-1);
  for(const id of Object.keys(levels))assert.deepEqual(result.levels[id],[...levels[id]].sort((a,b)=>Math.abs(a)-Math.abs(b)||a-b));
  assert.deepEqual(result.selected.sort(),[...selected].sort());assert.deepEqual(result.order,D.ids.filter(id=>levels[id]));
  ok(true,'Mức, cạnh và topo lọc khớp mọi route trong biên: '+mode);
 }
 const full=F.buildTrace().at(-1);assert.deepEqual(full.levels,D.relationLevels);ok(true,'Fixture cũ và Builder mới thống nhất relationLevels');
 const both=F.buildTrace('both').at(-1);assert.deepEqual(both.levels.P08,[-1,-2]);ok(!both.order.includes('P06'),'BOTH không lấy đồng phụ huynh P06');
 const diamond={ids:['A','B','C','T'],edges:[['A','B'],['A','C'],['B','T'],['C','T']]},dt=F.buildTrace({target:'T',k:3,direction:'ANCESTORS'},diamond);
 assert.deepEqual(dt.at(-1).levels.A,[2]);ok(dt.filter(s=>s.type==='VISIT'&&s.current[0]==='A').length===1&&dt.at(-1).edges.length===4,'Diamond DP: A chỉ xử lý một lần, giữ đủ các cạnh dù mức trùng');
 for(const gender of ['MALE','FEMALE','UNKNOWN'])for(const l of [0,1,2,3,4,-1,-2,-3,-4]){
  const label=F.label(l,gender);assert.equal(Math.sign(l)*(label.greatDegree?label.greatDegree+2:Math.abs(l)),l);
  if(l&&Math.abs(l)>2)assert.equal(label.greatDegree,Math.abs(l)-2);
 }
 assert.equal(F.label(-1,'UNKNOWN').code,'CHILD');assert.equal(F.label(3,'MALE').code,'GREAT_GRANDFATHER_1');assert.equal(F.label(-4,'FEMALE').code,'GREAT_GRANDDAUGHTER_2');
 ok(true,'Ma trận nhãn: SELF, hai hướng, ba giới tính và greatDegree');
 const pw=require(path.join(process.env.USERPROFILE,'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright')),browser=await pw.chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 const context=await browser.newContext({viewport:{width:1920,height:1080},reducedMotion:'reduce'});await context.setOffline(true);const p=await context.newPage();
 p.on('pageerror',e=>report.errors.push(e.message));p.on('requestfailed',r=>report.failed.push(r.url()));p.on('request',r=>{if(/^https?:/.test(r.url()))report.external.push(r.url())});
 await p.goto(pathToFileURL(path.join(root,'index.html')).href);await p.waitForFunction(()=>window.INPUT_SECTION_READY);await p.evaluate(()=>document.fonts.ready);
 const ids=['family-pipeline-overview','family-builder-method','family-dp-order','family-builder-trace','family-label-rules','family-label-trace','kahn-family-tree'];
 async function go(id){await p.evaluate(id=>location.hash='#/'+([...document.querySelectorAll('.deck>.slide')].findIndex(s=>s.id===id)+1),id);await p.waitForFunction(id=>document.querySelector('.deck>.is-active')?.id===id,id);await p.waitForTimeout(70)}
 async function inspect(id,tag){
  const x=await p.locator('#'+id).evaluate(r=>{const b=r.getBoundingClientRect(),foot=r.querySelector('.xw-footer').getBoundingClientRect(),nav=document.querySelector('.fg-nav').getBoundingClientRect(),bad=[];
   for(const n of r.querySelectorAll('h2,h3,p,li,table,.fv-state,.fv-label-inspector,.fv-message,.kx-order-band,.fv-output,.fv-label-notes,.fv-mini-steps')){const q=n.getBoundingClientRect();if(q.width&&q.height&&(q.left<b.left+35||q.right>b.right-35||q.bottom>Math.min(foot.top,nav.top)-4))bad.push(n.textContent.slice(0,90))}
   for(const n of r.querySelectorAll('.kx-person')){const rect=n.querySelector('rect').getBBox();for(const t of n.querySelectorAll('.kx-node-id,.kx-node-gender,.kx-node-role')){const q=t.getBBox();if(q.width&&(q.x<rect.x+4||q.x+q.width>rect.x+rect.width-4))bad.push('Node text: '+t.textContent)}}
   for(const td of r.querySelectorAll('.fv-label-matrix td'))if(td.scrollWidth>td.clientWidth+1)bad.push('Label cell overflow: '+td.textContent);
   return {id:r.id,width:innerWidth,bad}});x.state=tag;report.layouts.push(x);
  const f=path.join(out,id+'-'+x.width+'-'+tag+'.png');await p.screenshot({path:f});report.screenshots.push(path.relative(root,f));
 }
 for(const [w,h] of [[1920,1080],[1440,900],[1366,768]]){await p.setViewportSize({width:w,height:h});for(const id of ids){await go(id);const len=await p.evaluate(id=>SectionV2.controllers.get(id).events.length,id);for(const i of [...new Set([0,Math.floor(len/2),len-1])]){await p.evaluate(({id,i})=>SectionV2.controllers.get(id).set(i,false),{id,i});await inspect(id,String(i))}ok(await p.locator('#fg-v2-control-slot .v2-controls').count()===1,'Dock duy nhất '+id+' '+w)}}
 for(const id of ['family-builder-trace','family-label-trace']){await go(id);for(const mode of ['full','near','both']){
  await p.evaluate(({id,mode})=>SectionV2.controllers.get(id).select(mode),{id,mode});const len=await p.evaluate(id=>SectionV2.controllers.get(id).events.length,id);
  for(let i=0;i<len;i++){await p.evaluate(({id,i})=>SectionV2.controllers.get(id).set(i,false),{id,i});
   if(id==='family-builder-trace'){const matches=await p.evaluate(()=>{const c=SectionV2.controllers.get('family-builder-trace'),s=c.state;return [...c.r.querySelectorAll('[data-level-person]')].every(r=>r.querySelector('td').textContent===(s.levels[r.dataset.levelPerson]?'['+s.levels[r.dataset.levelPerson].map(FamilyViewData.signed).join(', ')+']':'—'))});assert.ok(matches)}
  }
  await inspect(id,mode+'-result');ok(true,id+' đúng mọi snapshot '+mode);
  await p.locator('.fg-nav [data-v2-action="reset"]').click();ok(await p.evaluate(id=>SectionV2.controllers.get(id).cursor===0,id),'Reset '+id+' '+mode);
 }}
 const mc=await browser.newContext({viewport:{width:1366,height:768},reducedMotion:'no-preference'});await mc.setOffline(true);const mp=await mc.newPage();mp.on('pageerror',e=>report.errors.push(e.message));
 await mp.goto(pathToFileURL(path.join(root,'index.html')).href+'?slide=family-builder-trace');await mp.waitForFunction(()=>window.INPUT_SECTION_READY);await mp.waitForTimeout(1100);
 const firstEdge=F.buildTrace().findIndex(s=>s.type==='EDGE');
 await mp.evaluate(i=>SectionV2.controllers.get('family-builder-trace').set(i,true),firstEdge);await mp.waitForTimeout(90);
 const y1=Number(await mp.locator('#family-builder-trace .kx-dot').getAttribute('cy'));await mp.waitForTimeout(160);const y2=Number(await mp.locator('#family-builder-trace .kx-dot').getAttribute('cy'));
 ok(y2<y1,'Ancestor chạy điểm sáng ngược cạnh về phía cha/mẹ; mũi tên gốc giữ nguyên');
 await mp.evaluate(()=>{const c=SectionV2.controllers.get('family-builder-trace');c.togglePlay();c.togglePlay()});const dot=await mp.locator('.kx-dot').getAttribute('cy');await mp.waitForTimeout(180);ok(await mp.locator('.kx-dot').getAttribute('cy')===dot,'Pause giữ nguyên bước traversal và điểm sáng');
 await mp.locator('#family-builder-trace [data-family-case="both"]').click();await mp.waitForTimeout(1700);ok(await mp.evaluate(()=>{const c=SectionV2.controllers.get('family-builder-trace');return c.mode==='both'&&c.cursor===0&&!c.running})&&await mp.locator('.kx-dot').count()===0,'Đổi query hủy animation/timer của lượt cũ');
 await mp.evaluate(()=>{const c=SectionV2.controllers.get('family-builder-trace');c.select('full');c.controls.querySelector('select').value='600';c.togglePlay()});
 await mp.waitForFunction(()=>{const c=SectionV2.controllers.get('family-builder-trace');return c.state.type==='RESULT'&&!c.running},null,{timeout:60000});
 ok(await mp.evaluate(()=>{const c=SectionV2.controllers.get('family-builder-trace');return c.state.levels.P05.join(',')==='1,2'&&c.state.selected.length===8}), 'Autoplay topo-DP Builder chạy hết và giữ đủ hai mức P05 cùng tám cạnh');
 await mp.locator('.fg-nav [data-v2-action="reset"]').click();await mp.locator('.fg-nav [data-v2-action="play"]').click();await mp.waitForTimeout(160);await mp.evaluate(()=>location.hash='#/34');await mp.waitForTimeout(1500);
 ok(await mp.evaluate(()=>SectionV2.controllers.get('family-builder-trace').cursor===0)&&await mp.locator('.kx-dot,.kx-flight').count()===0,'Rời slide dừng cập nhật và dọn hiệu ứng');
 await mc.close();
 const issues=report.layouts.filter(x=>x.bad.length);report.layoutIssues=issues;report.functionalPassed=true;report.visualGeometryPassed=!issues.length;
 ok(!report.errors.length&&!report.failed.length&&!report.external.length,'Offline không lỗi JS, request ngoài hoặc thiếu asset');await fs.writeFile(path.join(__dirname,'family-view-report.json'),JSON.stringify(report,null,2));await browser.close();ok(!issues.length,'Không tràn/chồng ở các trạng thái kiểm định');console.log(JSON.stringify({checks:report.checks.length,screenshots:report.screenshots.length,layoutIssues:issues},null,2));
})().catch(e=>{console.error(e);process.exit(1)});
