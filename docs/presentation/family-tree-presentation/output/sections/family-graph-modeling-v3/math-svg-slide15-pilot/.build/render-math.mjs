import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import MathJax from 'mathjax';
import {createRequire} from 'node:module';
const here=path.dirname(fileURLToPath(import.meta.url));
const mj=path.join(here,'math-renderer','node_modules','mathjax');
const sharpRequire=createRequire('C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp/package.json');
const sharp=sharpRequire('sharp');
await MathJax.init({loader:{paths:{mathjax:pathToFileURL(mj+'/').href},load:['input/tex','output/svg']},svg:{fontCache:'none'}});
const formulas=[
 {id:'math-01-definitions',name:'s15_body_definitions',latex:'n=\\lvert V\\rvert,\\quad m=\\lvert E\\rvert',role:'DISPLAY_MATH',pt:20,align:'center'},
 {id:'math-02-rows-cost',name:'s15_body_rows_cost',latex:'\\mathcal{O}(n)',role:'INLINE_MATH',pt:14,align:'baseline-after-row1'},
 {id:'math-03-entries-cost',name:'s15_body_entries_cost',latex:'\\mathcal{O}(m)',role:'INLINE_MATH',pt:14,align:'baseline-after-row2'},
 {id:'math-04-sum',name:'s15_body_sum',latex:'\\mathcal{O}(n)+\\mathcal{O}(m)=\\mathcal{O}(n+m)',role:'KEY_EQUATION',pt:24,align:'center'},
 {id:'math-05-constant',name:'s15_body_constant_equation',latex:'\\mathcal{O}(2n+2m)=\\mathcal{O}(n+m)',role:'DISPLAY_MATH',pt:20,align:'center'}
];
const records=[];
for (const f of formulas) {
 const node=await MathJax.tex2svgPromise(f.latex,{display:f.role!=='INLINE_MATH'});
 let xml=MathJax.startup.adaptor.serializeXML(node);
 const m=xml.match(/<svg\b[\s\S]*?<\/svg>/);
 if(!m) throw new Error(`MathJax produced no SVG for ${f.id}`);
 let svg=m[0];
 const view=svg.match(/viewBox="([^"]+)"/);
 const width=svg.match(/width="([0-9.]+)ex"/);
 const height=svg.match(/height="([0-9.]+)ex"/);
 const baseline=svg.match(/vertical-align:\s*(-?[0-9.]+)ex/);
 if(!view||!width||!height) throw new Error(`Missing measurable SVG metrics for ${f.id}`);
 const [vx,vy,vw,vh]=view[1].trim().split(/\s+/).map(Number);
 const widthEx=Number(width[1]),heightEx=Number(height[1]);
 const pxPerPt=96/72,exPerEm=.5;
 const widthPt=widthEx*exPerEm*f.pt,heightPt=heightEx*exPerEm*f.pt;
 const widthPx=widthPt*pxPerPt,heightPx=heightPt*pxPerPt;
 const baselineDepthEx=baseline?Math.abs(Number(baseline[1])):0;
 const baselineTopPt=(heightEx-baselineDepthEx)*exPerEm*f.pt;
 svg=svg.replace(/width="[0-9.]+ex"/,`width="${widthPx.toFixed(4)}px"`).replace(/height="[0-9.]+ex"/,`height="${heightPx.toFixed(4)}px"`);
 svg=svg.replace(/style="[^"]*"/,'').replaceAll('currentColor','#000000').replace('<svg ',`<svg aria-label="${f.latex.replaceAll('&','&amp;').replaceAll('"','&quot;')}" data-latex="${f.latex.replaceAll('&','&amp;').replaceAll('"','&quot;')}" preserveAspectRatio="xMidYMid meet" `);
 svg=svg.replace('<svg ',`<svg `).replace('>',`><title>${f.latex.replaceAll('&','&amp;').replaceAll('<','&lt;')}</title>`.replace(/^/,''));
 // Restore only the first SVG opening tag; title belongs directly inside it.
 svg=svg.replace(/<svg ([^>]*)>(?!<title>)/,`<svg $1><title>${f.latex.replaceAll('&','&amp;').replaceAll('<','&lt;')}</title>`);
 const svgPath=path.join(here,'math-assets',`${f.id}.svg`);
 const pngPath=path.join(here,'.build',`${f.id}-fallback.png`);
 await fs.mkdir(path.dirname(pngPath),{recursive:true});
 await fs.writeFile(svgPath,svg,'utf8');
 await sharp(Buffer.from(svg)).png({density:288}).toFile(pngPath);
 const pngMeta=await sharp(pngPath).metadata();
 records.push({...f,renderer:'MathJax 4.1.3 SVG',svgPath:`math-assets/${f.id}.svg`,svgSha256:(await import('node:crypto')).createHash('sha256').update(svg).digest('hex'),viewBox:view[1],widthEx,heightEx,widthPt:Number(widthPt.toFixed(4)),heightPt:Number(heightPt.toFixed(4)),widthPx:Number(widthPx.toFixed(4)),heightPx:Number(heightPx.toFixed(4)),baselineDepthEx:Number(baselineDepthEx.toFixed(5)),baselineFromTopPt:Number(baselineTopPt.toFixed(4)),fallbackPngPath:`.build/${f.id}-fallback.png`,fallbackPngSize:[pngMeta.width,pngMeta.height],sourcePreserved:svg.includes(`data-latex="${f.latex.replaceAll('&','&amp;')}"`),externalReferences:/href="https?:/.test(svg)});
}
await fs.writeFile(path.join(here,'math-assets','metadata.json'),JSON.stringify({schema:'familygraph.math-svg-pilot.v1',createdAt:'2026-10-22',renderer:'MathJax 4.1.3',sourceOfTruth:'LaTeX',formulas:records},null,2)+'\n','utf8');
console.log(JSON.stringify(records.map(({id,role,pt,widthPt,heightPt,baselineFromTopPt,viewBox,sourcePreserved,externalReferences})=>({id,role,pt,widthPt,heightPt,baselineFromTopPt,viewBox,sourcePreserved,externalReferences})),null,2));
