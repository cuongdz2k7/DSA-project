import fs from 'node:fs/promises';
import path from 'node:path';
import { createRequire } from 'node:module';
import { pathToFileURL, fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const outRoot = path.join(root, 'math-svg-full-deck-v1');
const assetDir = path.join(outRoot, 'math-assets');
const buildDir = path.join(outRoot, '.build');
await fs.mkdir(assetDir, { recursive: true });
await fs.mkdir(buildDir, { recursive: true });

const mjRoot = path.join(root, 'math-svg-slide15-pilot', '.build', 'math-renderer', 'node_modules', 'mathjax');
const MathJax = (await import(pathToFileURL(path.join(mjRoot, 'node-main.mjs')).href)).default;
await MathJax.init({
  loader: { paths: { mathjax: pathToFileURL(mjRoot + path.sep).href }, load: ['input/tex', 'output/svg'] },
  svg: { fontCache: 'none' },
});
const require = createRequire('C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp/package.json');
const sharp = require('sharp');

const formulas = [
  {id:'m04-criterion-implies',slide:4,name:'s04_body_criterion__math_02',source:'⇒',latex:'\\Rightarrow',role:'INLINE_MATH',pt:14,align:'inline'},
  {id:'m05-no-direct-edge',slide:5,name:'s05_body_conclusion__math_09',source:'A → E',latex:'A\\to E',role:'INLINE_MATH',pt:14,align:'inline'},
  {id:'m06-direction-arrow',slide:6,name:'s06_body_prompt_inline_arrow',source:'→',latex:'\\to',role:'INLINE_MATH',pt:14,align:'inline',kind:'inline-split'},
  {id:'m07-graph-definition',slide:7,name:'s07_body_model_equation',source:'G = (V, E)',latex:'G=(V,E)',role:'DISPLAY_MATH',pt:20,align:'center'},
  {id:'m07-vertex-set',slide:7,name:'s07_body_vertex_symbol',source:'V',latex:'V',role:'INLINE_MATH',pt:14,align:'center'},
  {id:'m07-edge-set',slide:7,name:'s07_body_edge_symbol',source:'E',latex:'E',role:'INLINE_MATH',pt:14,align:'center'},
  {id:'m07-ordered-pair',slide:7,name:'s07_body_edge_pair',source:'(p, c)',latex:'(p,c)',role:'INLINE_MATH',pt:14,align:'center'},
  {id:'m07-directed-relation',slide:7,name:'s07_body_direction_equation',source:'p → c',latex:'p\\to c',role:'DISPLAY_MATH',pt:20,align:'center'},
  {id:'m07-ancestor-path',slide:7,name:'s07_body_path_equation',source:'A → C → E',latex:'A\\to C\\to E',role:'DISPLAY_MATH',pt:20,align:'center'},
  {id:'m08-edge-ce',slide:8,name:'s08_body_edges__math_02',source:'C → E',latex:'C\\to E',role:'INLINE_MATH',pt:14,align:'inline'},
  {id:'m08-edge-ac',slide:8,name:'s08_body_edges__math_04',source:'A → C',latex:'A\\to C',role:'INLINE_MATH',pt:14,align:'inline'},
  {id:'m08-edge-bc',slide:8,name:'s08_body_edges__math_06',source:'B → C',latex:'B\\to C',role:'INLINE_MATH',pt:14,align:'inline'},
  {id:'m09-path-eca',slide:9,name:'s09_body_paths__math_01',source:'E → C → A',latex:'E\\to C\\to A',role:'INLINE_MATH',pt:14,align:'center'},
  {id:'m09-path-da',slide:9,name:'s09_body_paths__math_03',source:'D → A',latex:'D\\to A',role:'INLINE_MATH',pt:14,align:'center'},
  {id:'m09-path-ecb',slide:9,name:'s09_body_paths__math_04',source:'E → C → B',latex:'E\\to C\\to B',role:'INLINE_MATH',pt:14,align:'center'},
  {id:'m09-path-db',slide:9,name:'s09_body_paths__math_06',source:'D → B',latex:'D\\to B',role:'INLINE_MATH',pt:14,align:'center'},
  {id:'m10-counterexample-edge',slide:10,name:'s10_body_prompt__math_02',source:'E → A',latex:'E\\to A',role:'INLINE_MATH',pt:14,align:'inline'},
  {id:'m10-directed-cycle',slide:10,name:'s10_body_cycle_head__math_01',source:'A → C → E → A',latex:'A\\to C\\to E\\to A',role:'DISPLAY_MATH',pt:20,align:'center'},
  {id:'m11-counterexample-edge',slide:11,name:'s11_body_prompt__math_02',source:'E → A',latex:'E\\to A',role:'INLINE_MATH',pt:14,align:'inline'},
  {id:'m11-undirected-cycle',slide:11,name:'s11_body_undirected__math_01',source:'A - C - B - D - A',latex:'A-C-B-D-A',role:'INLINE_MATH',pt:14,align:'inline'},
  {id:'m13-directed-relation',slide:13,name:'s13_body_prompt__math_01',source:'p → c',latex:'p\\to c',role:'INLINE_MATH',pt:14,align:'inline'},
  {id:'m13-edge-ac',slide:13,name:'s13_body_reason__math_01',source:'A → C',latex:'A\\to C',role:'INLINE_MATH',pt:14,align:'inline'},
  {id:'m13-edge-ad',slide:13,name:'s13_body_reason__math_03',source:'A → D',latex:'A\\to D',role:'INLINE_MATH',pt:14,align:'inline'},
  {id:'m14-edge-ce',slide:14,name:'s14_body_prompt__math_02',source:'C → E',latex:'C\\to E',role:'INLINE_MATH',pt:14,align:'inline'},
  {id:'m14-directed-relation',slide:14,name:'s14_body_rule__math_01',source:'p → c',latex:'p\\to c',role:'INLINE_MATH',pt:14,align:'inline'},
  ...['D','E','F'].map((row,i)=>({id:`m13-empty-children-${row.toLowerCase()}`,slide:13,name:`table:children:${row}:empty`,source:'∅',latex:'\\varnothing',role:'INLINE_MATH',pt:14,align:'cell-center',kind:'table-cell',row:i+4,col:1})),
  ...['A','B','F'].map((row,i)=>({id:`m14-empty-parents-${row.toLowerCase()}`,slide:14,name:`table:parents:${row}:empty`,source:'∅',latex:'\\varnothing',role:'INLINE_MATH',pt:14,align:'cell-center',kind:'table-cell',row:[1,2,6][i],col:1})),
];

const esc = s => s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const records=[];
for(const f of formulas){
  // MathJax emits one SVG per inline token for display:false. Use a single
  // measured SVG for every expression, then position inline assets by baseline.
  const node=await MathJax.tex2svgPromise(f.latex,{display:true});
  const serialized=MathJax.startup.adaptor.serializeXML(node);
  const match=serialized.match(/<svg\b[\s\S]*?<\/svg>/);
  if(!match) throw new Error(`No SVG emitted for ${f.id}`);
  let svg=match[0];
  const view=svg.match(/viewBox="([^"]+)"/), width=svg.match(/width="([0-9.]+)ex"/), height=svg.match(/height="([0-9.]+)ex"/);
  const baseline=svg.match(/vertical-align:\s*(-?[0-9.]+)ex/);
  if(!view||!width||!height) throw new Error(`Missing dimensions for ${f.id}`);
  const [vx,vy,vw,vh]=view[1].trim().split(/\s+/).map(Number);
  const widthEx=Number(width[1]),heightEx=Number(height[1]);
  const emPerEx=0.5, pxPerPt=96/72;
  const widthPt=widthEx*emPerEx*f.pt, heightPt=heightEx*emPerEx*f.pt;
  const widthPx=widthPt*pxPerPt,heightPx=heightPt*pxPerPt;
  const baselineDepthEx=baseline?Math.abs(Number(baseline[1])):0;
  const baselineFromTopPt=(heightEx-baselineDepthEx)*emPerEx*f.pt;
  svg=svg.replace(/width="[0-9.]+ex"/,`width="${widthPx.toFixed(4)}px"`).replace(/height="[0-9.]+ex"/,`height="${heightPx.toFixed(4)}px"`);
  svg=svg.replace(/\sstyle="[^"]*"/, '').replaceAll('currentColor','#000000');
  svg=svg.replace(/<svg\b([^>]*)>/,(_,attrs)=>`<svg${attrs} aria-label="${esc(f.latex)}" data-latex="${esc(f.latex)}" preserveAspectRatio="xMidYMid meet"><title>${esc(f.latex)}</title>`);
  if(!svg.includes('data-mml-node="math"') || !svg.includes('<path')) throw new Error(`Incomplete math SVG for ${f.id}`);
  const symbolChecks=[
    ['\\to','data-c="2192"'],['\\Rightarrow','data-c="21D2"'],['\\varnothing','data-c="2205"'],
  ];
  for(const [token,marker] of symbolChecks){
    const expected=f.latex.split(token).length-1;
    const actual=svg.split(marker).length-1;
    if(expected!==actual) throw new Error(`${f.id}: ${token} count expected ${expected}, SVG has ${actual}`);
  }
  const svgPath=path.join(assetDir,`${f.id}.svg`),pngPath=path.join(buildDir,`${f.id}-fallback.png`);
  await fs.writeFile(svgPath,svg,'utf8');
  await sharp(Buffer.from(svg)).png({density:288}).toFile(pngPath);
  const pngMeta=await sharp(pngPath).metadata();
  records.push({...f,renderer:'MathJax 4.1.3 SVG',svgPath:`math-assets/${f.id}.svg`,svgSha256:(await import('node:crypto')).createHash('sha256').update(svg).digest('hex'),viewBox:view[1],viewBoxWidth:vw,viewBoxHeight:vh,widthEx,heightEx,widthPt:Number(widthPt.toFixed(4)),heightPt:Number(heightPt.toFixed(4)),widthPx:Number(widthPx.toFixed(4)),heightPx:Number(heightPx.toFixed(4)),baselineDepthEx:Number(baselineDepthEx.toFixed(5)),baselineFromTopPt:Number(baselineFromTopPt.toFixed(4)),fallbackPngPath:`.build/${f.id}-fallback.png`,fallbackPngSize:[pngMeta.width,pngMeta.height],sourcePreserved:svg.includes(`data-latex="${esc(f.latex)}"`),externalReferences:/href="https?:|url\(https?:/i.test(svg)});
}
const manifest={schema:'familygraph.full-deck-technical-typography.v1',sourceOfTruth:'LaTeX',renderer:'MathJax 4.1.3 SVG',classes:['MATH','CODE','PROSE','DATA_LABEL'],math:records};
await fs.writeFile(path.join(outRoot,'math-manifest.json'),JSON.stringify(manifest,null,2)+'\n','utf8');
await fs.writeFile(path.join(assetDir,'metadata.json'),JSON.stringify({schema:'familygraph.full-deck-math-svg.v1',renderer:'MathJax 4.1.3',sourceOfTruth:'LaTeX',formulas:records},null,2)+'\n','utf8');
await fs.writeFile(path.join(assetDir,'RENDERER.md'),`# Math SVG assets\n\n- Renderer: MathJax 4.1.3 TeX input and SVG output.\n- LaTeX source, role, point size, SVG metrics, baseline metric, and hashes are recorded in metadata.json.\n- SVG is the primary vector image; a PNG fallback is embedded only for compatibility.\n- SVG images are selectable and scalable in PowerPoint, but are not Equation Editor objects.\n`,'utf8');
console.log(JSON.stringify({formulaCount:records.length,formulas:records.map(({id,slide,name,latex,role,pt,widthPt,heightPt,baselineFromTopPt})=>({id,slide,name,latex,role,pt,widthPt,heightPt,baselineFromTopPt}))},null,2));
