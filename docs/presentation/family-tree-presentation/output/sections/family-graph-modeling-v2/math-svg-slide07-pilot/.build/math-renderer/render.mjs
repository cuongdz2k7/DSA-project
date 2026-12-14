import {createRequire} from 'node:module';
import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import crypto from 'node:crypto';
const root=path.resolve('../..'); // cwd .build/math-renderer? actually from launch cwd repository
const out=path.resolve('C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot');
const require=createRequire(import.meta.url); const sharp=require('C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp');
const mjDir=path.resolve('node_modules/mathjax');
const MathJax=(await import('mathjax')).default;
await MathJax.init({loader:{paths:{mathjax:pathToFileURL(mjDir+'/').href},load:['input/tex','output/svg']},svg:{fontCache:'none'}});
const specs=[
 {id:'math-01-graph',name:'s07_body_definition',latex:'G=(V,E)',role:'DISPLAY_MATH',pt:20,align:'left',display:'G = (V, E)'},
 {id:'math-02-v',name:'s07_inline_v',latex:'V',role:'INLINE_MATH',pt:14,align:'baseline',display:'V'},
 {id:'math-03-e',name:'s07_inline_e',latex:'E',role:'INLINE_MATH',pt:14,align:'baseline',display:'E'},
 {id:'math-04-pc',name:'s07_inline_pc',latex:'(p,c)',role:'INLINE_MATH',pt:14,align:'baseline',display:'(p, c)'},
 {id:'math-05-edge',name:'s07_inline_edge',latex:'p\\to c',role:'INLINE_MATH',pt:14,align:'baseline',display:'p → c'},
 {id:'math-06-path',name:'s07_inline_path',latex:'A\\to C\\to E',role:'INLINE_MATH',pt:14,align:'baseline',display:'A → C → E'}
];
const formulas=[];
for(const f of specs){
 const node=await MathJax.tex2svgPromise(f.latex,{display:true});
 let svg=MathJax.startup.adaptor.serializeXML(node).match(/<svg\b[\s\S]*?<\/svg>/)?.[0];
 if(!svg)throw Error('No SVG for '+f.id);
 const style=svg.match(/style="vertical-align:\s*([^;]+)"/)?.[1]||'0ex';
 svg=svg.replace(/currentColor/g,'#000000').replace(/style="[^"]*"/g,'');
 const m=svg.match(/viewBox="([^"]+)"/); const vb=m[1].trim().split(/[ ,]+/).map(Number); const wm=svg.match(/width="([0-9.]+)ex"/),hm=svg.match(/height="([0-9.]+)ex"/); const wEx=Number(wm[1]),hEx=Number(hm[1]);
 const scale=f.pt*0.5; const widthPt=wEx*scale,heightPt=hEx*scale;
 svg=svg.replace(/width="[0-9.]+ex"/,`width="${(widthPt/72*96).toFixed(4)}px"`).replace(/height="[0-9.]+ex"/,`height="${(heightPt/72*96).toFixed(4)}px"`);
 let baselineFromTopPt;
 if(f.role==='INLINE_MATH'){
  const depth=parseFloat(style)||0; baselineFromTopPt=(hEx-Math.abs(depth))*scale;
 } else baselineFromTopPt=(hEx-Math.abs(parseFloat(style)||0))*scale;
 const dest=path.join(out,'math-assets',f.id+'.svg'); await fs.writeFile(dest,svg);
 const png=await sharp(Buffer.from(svg)).resize({width:Math.round(widthPt/72*96*4)}).png().toBuffer(); await fs.writeFile(path.join(out,'.build',f.id+'-fallback.png'),png);
 f.svgPath='math-assets/'+f.id+'.svg'; f.svgSha256=crypto.createHash('sha256').update(svg).digest('hex');f.viewBox=vb.join(' ');f.viewBoxWidth=vb[2];f.viewBoxHeight=vb[3];f.widthEx=wEx;f.heightEx=hEx;f.widthPt=widthPt;f.heightPt=heightPt;f.widthPx=widthPt/72*96;f.heightPx=heightPt/72*96;f.baselineFromTopPt=baselineFromTopPt;f.fallbackPngPath='.build/'+f.id+'-fallback.png';f.sourcePreserved=true;f.externalReferences=false;f.renderer='MathJax 4.1.3 SVG'; formulas.push(f);
}
const meta={schema:'familygraph.math-svg-pilot.v1',createdAt:'2026-10-22',renderer:'MathJax 4.1.3',sourceOfTruth:'LaTeX',sourcePptx:'Family Graph Modeling v2 original before typography LaTeX edits',formulas};
await fs.writeFile(path.join(out,'math-assets','metadata.json'),JSON.stringify(meta,null,2)+'\n'); console.log(JSON.stringify(formulas.map(({id,latex,role,pt,widthPt,heightPt,baselineFromTopPt})=>({id,latex,role,pt,widthPt,heightPt,baselineFromTopPt})),null,2));


