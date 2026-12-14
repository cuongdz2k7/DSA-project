import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import {fileURLToPath,pathToFileURL} from 'node:url';
import MathJax from 'mathjax';
import {createRequire} from 'node:module';
const runtimeDir=path.dirname(fileURLToPath(import.meta.url));
const outDir=path.resolve(runtimeDir,'..','..');
const mj=path.join(runtimeDir,'node_modules','mathjax');
const sharpRequire=createRequire('C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp/package.json');
const sharp=sharpRequire('sharp');
const xml=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;');
await MathJax.init({loader:{paths:{mathjax:pathToFileURL(mj+'/').href},load:['input/tex','output/svg']},svg:{fontCache:'none'}});
const formulas=[
 {id:'math-01-definitions',name:'s15_body_definitions',latex:'n=\\lvert V\\rvert,\\quad m=\\lvert E\\rvert',role:'DISPLAY_MATH',pt:20,align:'center',sourceDisplay:'n = |V|, m = |E|'},
 {id:'math-02-rows-cost',name:'s15_body_rows_cost',latex:'\\mathcal{O}(n)',role:'INLINE_MATH',pt:14,align:'baseline-after-row1',sourceDisplay:'O(n)'},
 {id:'math-03-entries-cost',name:'s15_body_entries_cost',latex:'\\mathcal{O}(m)',role:'INLINE_MATH',pt:14,align:'baseline-after-row2',sourceDisplay:'O(m)'},
 {id:'math-04-sum',name:'s15_body_sum',latex:'\\mathcal{O}(n)+\\mathcal{O}(m)=\\mathcal{O}(n+m)',role:'KEY_EQUATION',pt:24,align:'center',sourceDisplay:'O(n) + O(m) = O(n + m)'},
 {id:'math-05-constant',name:'s15_body_constant_equation',latex:'\\mathcal{O}(2n+2m)=\\mathcal{O}(n+m)',role:'DISPLAY_MATH',pt:20,align:'center',sourceDisplay:'O(2n + 2m) = O(n + m)'}
];
const records=[];
for (const f of formulas) {
 const node=await MathJax.tex2svgPromise(f.latex,{display:f.role!=='INLINE_MATH'});
 const xmlOut=MathJax.startup.adaptor.serializeXML(node);
 const match=xmlOut.match(/<svg\b[\s\S]*?<\/svg>/);
 if(!match) throw new Error(`MathJax produced no SVG for ${f.id}`);
 let svg=match[0];
 const view=svg.match(/viewBox="([^"]+)"/), width=svg.match(/width="([0-9.]+)ex"/), height=svg.match(/height="([0-9.]+)ex"/), baseline=svg.match(/vertical-align:\s*(-?[0-9.]+)ex/);
 if(!view||!width||!height) throw new Error(`Missing measurable SVG metrics for ${f.id}`);
 const [vx,vy,vw,vh]=view[1].trim().split(/\s+/).map(Number);
 const widthEx=Number(width[1]),heightEx=Number(height[1]),pxPerPt=96/72,exPerEm=.5;
 const widthPt=widthEx*exPerEm*f.pt,heightPt=heightEx*exPerEm*f.pt,widthPx=widthPt*pxPerPt,heightPx=heightPt*pxPerPt;
 const baselineDepthEx=baseline?Math.abs(Number(baseline[1])):0,baselineTopPt=(heightEx-baselineDepthEx)*exPerEm*f.pt;
 svg=svg.replace(/width="[0-9.]+ex"/,`width="${widthPx.toFixed(4)}px"`).replace(/height="[0-9.]+ex"/,`height="${heightPx.toFixed(4)}px"`);
 svg=svg.replace(/style="[^"]*"/,'').replaceAll('currentColor','#000000');
 svg=svg.replace(/<svg\b([^>]*)>/,`<svg$1><title>${xml(f.latex)}</title>`);
 if(!svg.includes(`data-latex="${xml(f.latex)}"`)) throw new Error(`LaTeX source missing from SVG ${f.id}`);
 const svgPath=path.join(outDir,'math-assets',`${f.id}.svg`),pngPath=path.join(outDir,'.build',`${f.id}-fallback.png`);
 await fs.mkdir(path.dirname(pngPath),{recursive:true});await fs.writeFile(svgPath,svg,'utf8');
 await sharp(Buffer.from(svg)).resize({width:Math.round(widthPx*4),height:Math.round(heightPx*4),fit:'fill'}).png().toFile(pngPath);
 const pngMeta=await sharp(pngPath).metadata();
 records.push({...f,renderer:'MathJax 4.1.3 SVG',svgPath:`math-assets/${f.id}.svg`,svgSha256:crypto.createHash('sha256').update(svg).digest('hex'),viewBox:view[1],viewBoxWidth:vw,viewBoxHeight:vh,widthEx,heightEx,widthPt:Number(widthPt.toFixed(4)),heightPt:Number(heightPt.toFixed(4)),widthPx:Number(widthPx.toFixed(4)),heightPx:Number(heightPx.toFixed(4)),baselineDepthEx:Number(baselineDepthEx.toFixed(5)),baselineFromTopPt:Number(baselineTopPt.toFixed(4)),fallbackPngPath:`.build/${f.id}-fallback.png`,fallbackPngSize:[pngMeta.width,pngMeta.height],sourcePreserved:true,externalReferences:/href="https?:/.test(svg)});
}
await fs.writeFile(path.join(outDir,'math-assets','metadata.json'),JSON.stringify({schema:'familygraph.math-svg-pilot.v1',createdAt:'2026-10-22',renderer:'MathJax 4.1.3',sourceOfTruth:'LaTeX',formulas:records},null,2)+'\n','utf8');
console.log(JSON.stringify(records.map(({id,role,pt,widthPt,heightPt,baselineFromTopPt,viewBox,sourcePreserved,externalReferences})=>({id,role,pt,widthPt,heightPt,baselineFromTopPt,viewBox,sourcePreserved,externalReferences})),null,2));


