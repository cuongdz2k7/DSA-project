const fs=require('node:fs'),path=require('node:path'),root=__dirname,specs=require('./dfs-slides.cjs');
const controls='<div class="v2-controls" role="group" aria-label="Điều khiển giải thích DFS"><button data-v2-action="prev">← Bước trước</button><button class="v2-primary" data-v2-action="play">▶ Phát</button><button data-v2-action="next">Bước tiếp →</button><button data-v2-action="reset">↺ Chạy lại</button><label>Tốc độ <select data-v2-speed><option value="1400">Chậm</option><option value="950" selected>Vừa</option><option value="600">Nhanh</option></select></label><output data-v2-counter></output></div>';
const old=JSON.parse(fs.readFileSync(path.join(root,'slides-manifest.json'),'utf8')),manifest=[];
for(const row of old){
 if(row.id==='input-normalize-model'||row.id==='dfs-visited-proof')continue;
 if(row.id in specs){if(row.id==='dfs-three-states')manifest.push({id:row.id,title:specs[row.id].title.replace(/<[^>]*>/g,'')});continue}
 manifest.push(row);
 if(row.id==='dfs-trace-cycle')for(const id of ['dfs-cycle-witness','dfs-complexity'])manifest.push({id,title:specs[id].title.replace(/<[^>]*>/g,'')});
}
manifest.forEach((s,i)=>{s.index=i+1;if(!specs[s.id])return;const d=specs[s.id];fs.writeFileSync(path.join(root,'slides',s.id+'.html'),'<section class="slide fg-slide v2-slide kx-slide df-lesson" data-kahn="true" id="'+s.id+'" data-title="'+s.title+'"><div class="xw-topline"></div><div class="xw-topbar"><div class="xw-tag"><span class="dot"></span>'+s.index+' · '+d.tag+'</div><div class="xw-page">FAMILYGRAPH / DFS</div></div><h2 class="xw-title-md">'+d.title+'</h2><div class="fg-content">'+require('./math-content.js').markHTML(d.html)+(s.id==='dfs-three-states'?'':controls)+'</div><div class="xw-footer"><span>DFS · đường hoạt động và trạng thái hoàn tất</span><span>'+s.index+' / '+manifest.length+'</span></div></section>')});
fs.writeFileSync(path.join(root,'slides-manifest.json'),JSON.stringify(manifest,null,2)+'\n');console.log('Authored DFS lessons; '+manifest.length+' slides.');
