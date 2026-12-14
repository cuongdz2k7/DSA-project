/* Shared LaTeX authoring and local KaTeX rendering, including step-generated prose. */
(function(root){
'use strict';
const pattern=/2\(k\s*[−-]\s*1\)|\bk\s*(?:=\s*\d+|[−-]\s*1)|\|level\||\d+\s*[≥≤]\s*\d+|ℓ|O\([^()\n]+\)|indeg\((?:v|c|P\d+)\)(?:\s*=\s*0)?|greatDegree\s*=\s*d\s*[−-]\s*2|D\s*=\s*k\s*[−-]\s*1|d\s*=\s*\|level\||d\s*≥\s*3|\|ℓ\|(?:\s*=\s*D)?|\|[VE]\||\(v,\s*ℓ\)|\bu\s*→\s*v\b|\bv\s*→\s*…\s*→\s*u\b/g;
function latex(s){return s.replace(/O\(/g,'\\mathcal{O}(').replace(/indeg/g,'\\operatorname{indeg}').replace(/greatDegree/g,'\\mathrm{greatDegree}').replace(/\|V\|/g,'\\lvert V\\rvert').replace(/\|E\|/g,'\\lvert E\\rvert').replace(/\|ℓ\|/g,'\\lvert\\ell\\rvert').replace(/\|level\|/g,'\\lvert\\mathrm{level}\\rvert').replace(/ℓ/g,'\\ell').replace(/≥/g,'\\ge ').replace(/≤/g,'\\le ').replace(/→/g,'\\to ').replace(/…/g,'\\cdots ').replace(/−/g,'-')}
function fragments(text){pattern.lastIndex=0;const a=[];let at=0;for(const m of text.matchAll(pattern)){a.push({text:text.slice(at,m.index)},{math:latex(m[0])});at=m.index+m[0].length}a.push({text:text.slice(at)});return a}
function markHTML(html){
 const stack=[];return html.split(/(<(?:"[^"]*"|'[^']*'|[^'">])*?>)/g).map(part=>{
  if(part.startsWith('<')){const end=part.match(/^<\/([\w-]+)/),start=part.match(/^<([\w-]+)/);if(end){if(stack.length)stack.pop()}else if(start&&!/\/$/.test(part.slice(0,-1))&&!/^(br|hr|input|img|meta|link|wbr)$/i.test(start[1]))stack.push({tag:start[1].toLowerCase(),skip:/\bdata-math\s*=/.test(part)||/^(pre|svg|script|style|button)$/i.test(start[1])});return part}
  if(stack.some(x=>x.skip))return part;
  // Enum names and snippets are source syntax, not mathematical prose.
  if(stack.at(-1)?.tag==='code'&&/[A-Z]+_[A-Z]+/.test(part))return part;
  return fragments(part).map(x=>x.math?'<span data-math="'+x.math+'"></span>':x.text).join('');
 }).join('');
}
function render(scope){
 if(!scope||!root.katex)return;
 const walk=document.createTreeWalker(scope,NodeFilter.SHOW_TEXT),todo=[];while(walk.nextNode()){
  const n=walk.currentNode,p=n.parentElement;if(!p||p.closest('[data-math],.katex,pre,svg,script,style,button'))continue;
  if(p.closest('code')&&/[A-Z]+_[A-Z]+/.test(n.data))continue;
  pattern.lastIndex=0;if(pattern.test(n.data))todo.push(n);
 }
 for(const n of todo){const f=document.createDocumentFragment();for(const x of fragments(n.data)){if(x.math){const e=document.createElement('span');e.dataset.math=x.math;f.append(e)}else f.append(document.createTextNode(x.text))}n.replaceWith(f)}
 const nodes=[...(scope.matches?.('[data-math]')?[scope]:[]),...scope.querySelectorAll('[data-math]')];for(const el of nodes){if(el.dataset.mathRendered===el.dataset.math&&el.querySelector('.katex'))continue;root.katex.render(el.dataset.math,el,{throwOnError:true,output:'htmlAndMathml',strict:'error'});el.dataset.mathRendered=el.dataset.math}
}
let observer;
function observe(scope){if(observer||!scope)return;observer=new MutationObserver(records=>{
 const roots=new Set();for(const m of records){const e=m.target.nodeType===3?m.target.parentElement:m.target;if(e&&e.closest&&e.closest('.slide')&&!e.closest('[data-math],.katex,svg,pre,script,style'))roots.add(e)}
 for(const e of roots)if(e.isConnected)render(e);observer.takeRecords();
});observer.observe(scope,{childList:true,characterData:true,subtree:true})}
const api={latex,fragments,markHTML,render,observe};if(typeof module==='object'&&module.exports)module.exports=api;else root.FGMath=api;
})(typeof window==='object'?window:globalThis);
