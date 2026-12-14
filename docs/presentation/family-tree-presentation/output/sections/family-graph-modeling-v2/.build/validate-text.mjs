import fs from 'node:fs/promises';import path from 'node:path';import {fileURLToPath} from 'node:url';import {createRequire} from 'node:module';
import {FileBlob,PresentationFile} from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const current=JSON.parse(await fs.readFile(path.join(root,'.build/current-build.json'),'utf8'));
await PresentationFile.importPptx(await FileBlob.load(current.pptx));
const require=createRequire('C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/package.json');
const {Canvas}=require('skia-canvas');const ctx=new Canvas(10,10).getContext('2d');
const checks=[];
function inspect(slide,e,cell=false){
 if(!e.text?.trim())return;
 const base=e.style??{},p=e.position,ins=base.insets??(cell?{left:7,right:7,top:4,bottom:4}:{});
 let paragraphs=e.paragraphs?.length?e.paragraphs:e.text.split('\n').map(t=>({text:t,runs:[{text:t,...base}]}));
 let widths=[],heights=[];
 for(const para of paragraphs){
  let width=0,height=0;
  for(const r of para.runs?.length?para.runs:[{text:para.text,...base}]){
   const size=r.fontSize??base.fontSize??16,font=r.typeface??base.typeface??'Roboto',bold=r.bold??base.bold??false;
   ctx.font=`${bold?'bold ':''}${size}px "${font}"`;const m=ctx.measureText(r.text??'');
   width+=m.width;height=Math.max(height,m.actualBoundingBoxAscent+m.actualBoundingBoxDescent,size);
  }
  widths.push(width);heights.push(height);
 }
 const w=Math.max(...widths),h=heights.reduce((a,b)=>a+b,0),availW=p.width-(ins.left??0)-(ins.right??0),availH=p.height-(ins.top??0)-(ins.bottom??0);
 let fits=w<=availW+.6&&h<=availH+.6&&base.autoFit!=='shrinkText';
 let circle=null;
 if(e.name?.startsWith('graph_model_node_')){
  const paddedW=w+16,paddedH=h+16;circle={paddedW,paddedH,requiredDiameter:Math.hypot(paddedW,paddedH),actualDiameter:p.width};
  fits=fits&&circle.requiredDiameter<=p.width+.1;
 }
 checks.push({slide,name:e.name??`cell_${e.row}_${e.column}`,text:e.text,width:w,height:h,availableWidth:availW,availableHeight:availH,circle,passed:fits});
}
for(let i=1;i<=current.slides;i++){
 const d=JSON.parse(await fs.readFile(path.join(current.renderDir,`slide-${String(i).padStart(2,'0')}.layout.json`),'utf8'));
 for(const e of d.elements){if(e.kind==='table'){for(const c of e.cells??[])inspect(i,c,true);}else if(e.scope==='slide')inspect(i,e);}
}
const failed=checks.filter(x=>!x.passed),result={ok:failed.length===0,method:'Text run metrics from final exported/reimported PPTX; actual fonts measured with skia-canvas. Not Microsoft PowerPoint rendering.',checked:checks.length,failed,checks};
await fs.writeFile(path.join(root,'.build',current.revision,'text-fit.json'),JSON.stringify(result,null,2));
console.log(JSON.stringify({ok:result.ok,checked:checks.length,failed}));if(failed.length)process.exitCode=1;
