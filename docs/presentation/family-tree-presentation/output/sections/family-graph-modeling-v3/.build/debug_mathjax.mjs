import {pathToFileURL} from 'node:url';
import path from 'node:path';
const mj='C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v3/math-svg-slide15-pilot/.build/math-renderer/node_modules/mathjax';
const MathJax=(await import(pathToFileURL(path.join(mj,'node-main.mjs')).href)).default;
await MathJax.init({loader:{paths:{mathjax:pathToFileURL(mj+'/').href},load:['input/tex','output/svg']},svg:{fontCache:'none'}});
for(const latex of ['A\\to E','E\\to C\\to A','A\\to C\\to E\\to A']){
 for(const display of [false,true]){
  const node=await MathJax.tex2svgPromise(latex,{display});
  const raw=MathJax.startup.adaptor.serializeXML(node);
  console.log('LATEX',JSON.stringify(latex),'DISPLAY',display,'SVGS',raw.split('<svg ').length-1);
  console.log(raw.slice(0,1000));
 }
}
