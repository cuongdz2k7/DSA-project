import MathJax from 'mathjax';
import {fileURLToPath,pathToFileURL} from 'node:url'; import path from 'node:path';
try {
 const mj=path.join(path.dirname(fileURLToPath(import.meta.url)),'node_modules','mathjax');
 await MathJax.init({loader:{paths:{mathjax:pathToFileURL(mj+'/').href},load:['input/tex','output/svg']},svg:{fontCache:'none'}});
 const node=await MathJax.tex2svgPromise('\\mathcal{O}(n)',{display:true});
 const out=MathJax.startup.adaptor.serializeXML(node); console.log(out.slice(0,700));
} catch(e){console.error(e.message); process.exitCode=1;}
