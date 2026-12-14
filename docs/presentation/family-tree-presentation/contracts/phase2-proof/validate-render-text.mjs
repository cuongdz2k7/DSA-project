import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
import {FileBlob,PresentationFile} from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root=path.dirname(fileURLToPath(import.meta.url));
const r=JSON.parse(await fs.readFile(path.join(root,'build-result.json'),'utf8'));
await PresentationFile.importPptx(await FileBlob.load(r.finalPptx));
const require=createRequire('C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/package.json');
const {Canvas,FontLibrary}=require('skia-canvas');const ctx=new Canvas(10,10).getContext('2d');
const checks=[];
function check(s,e,cell=false){
 if(!e.text?.trim())return;
 const st=e.style??{},font=st.typeface??'Roboto',size=st.fontSize??16;
 ctx.font=`${st.bold?'bold ':''}${size}px "${font}"`;
 const lines=e.text.split('\n'),metrics=lines.map(x=>ctx.measureText(x));
 const width=Math.max(...metrics.map(m=>m.width));
 const height=metrics.reduce((a,m)=>a+Math.max(m.actualBoundingBoxAscent+m.actualBoundingBoxDescent,size),0);
 const inset=st.insets??(cell?{left:5,right:5,top:3,bottom:3}:{}),box=e.position;
 const availW=box.width-(inset.left??0)-(inset.right??0),availH=box.height-(inset.top??0)-(inset.bottom??0);
 checks.push({slide:s,name:e.name??`table_cell_${e.row}_${e.column}`,text:e.text,font,fontPx:size,widthPx:width,heightPx:height,availableWidthPx:availW,availableHeightPx:availH,widthFits:width<=availW+.5,heightFits:height<=availH+.5,autoFit:st.autoFit??'none',wrap:st.wrap??'none'});
}
for(let i=1;i<=4;i++){
 const d=JSON.parse(await fs.readFile(path.join(r.renderDir,`slide-${String(i).padStart(2,'0')}.layout.json`),'utf8'));
 for(const e of d.elements){if(e.kind==='table'){for(const c of e.cells??[])check(i,c,true);}else if(['textbox','shape'].includes(e.kind))check(i,e);}
}
const failed=checks.filter(x=>!x.widthFits||!x.heightFits||x.autoFit==='shrinkText');
const result={ok:failed.length===0,method:'Measured text from exported/reimported PPTX layout with registered fonts; not PowerPoint application text metrics.',availableFonts:FontLibrary.families.filter(f=>/Prata|Roboto|Consolas/.test(f)),checked:checks.length,failures:failed,checks};
await fs.writeFile(path.join(root,'text-fit-validation.json'),JSON.stringify(result,null,2));
console.log(JSON.stringify({ok:result.ok,checked:result.checked,failures:failed}));
if(failed.length)process.exitCode=1;
