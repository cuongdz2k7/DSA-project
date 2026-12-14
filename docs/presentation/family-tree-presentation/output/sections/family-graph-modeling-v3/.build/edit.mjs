import fs from 'node:fs/promises';import path from 'node:path';import {fileURLToPath} from 'node:url';import {createRequire} from 'node:module';
import {FileBlob,PresentationFile,mathFromLatex,mathToDisplayText} from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),rev=process.argv[2]??'r1',stage=path.join(root,'.build',rev);
await fs.mkdir(stage,{recursive:true});
const manifest=JSON.parse(await fs.readFile(path.join(root,'technical-typography-manifest.json'),'utf8')),spec=JSON.parse(await fs.readFile(path.join(root,'specs.json'),'utf8'));
const R='C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const require=createRequire(path.join(R,'@oai/artifact-tool/package.json'));const {FontLibrary,Canvas}=require('skia-canvas');
const p=await PresentationFile.importPptx(await FileBlob.load(manifest.sourcePptx));const changes=[],maths=[],fragments=[],removed=[];
for(const f of ['Prata','Roboto','Consolas','Cambria Math'])if(!FontLibrary.families.includes(f))throw Error('Missing actual font '+f);
const ctx=new Canvas(20,20).getContext('2d');
const compile=latex=>{
 const converted=latex.replaceAll('\\varnothing','∅').replaceAll('\\Rightarrow','⇒').replaceAll('\\mathcal{O}','O').replaceAll('\\quad',' ').replaceAll('\\lvert','|').replaceAll('\\rvert','|');
 for(const command of converted.match(/\\[A-Za-z]+/g)??[])if(!['\\mathrm','\\to'].includes(command))throw Error('Unsupported LaTeX command: '+command);
 return converted;
};
const clean=s=>s.replace(/\s/g,'').replaceAll('–','-').replaceAll('𝒪','O');
const sourceLayouts=[];
for(let i=1;i<=15;i++)sourceLayouts.push(JSON.parse(await fs.readFile(path.join(path.dirname(manifest.sourcePptx),'.build/r3/renders',`slide-${String(i).padStart(2,'0')}.layout.json`),'utf8')));
function math(seg,o,name=o.name){
 const compiled=compile(seg.latex),m=mathFromLatex({latex:compiled,displayMode:'inline'}),display=mathToDisplayText(m);
 if(clean(display)!==clean(seg.text))throw Error('LaTeX semantic mismatch: '+JSON.stringify({source:seg.text,latex:seg.latex,compiled,display}));
 maths.push({slide:o.slide,name,owner:o.name,source:seg.text,latex:seg.latex,compiledLatex:compiled,displayText:display});return{latex:compiled,displayMode:'inline'};
}
function rich(object){
 const paragraphs=[[]];
 for(const seg of object.segments){
  if(seg.type==='MATH'){
   paragraphs.at(-1).push(math(seg,object));
  }else{
   const lines=seg.text.split('\n');
   lines.forEach((line,i)=>{if(i)paragraphs.push([]);if(line)paragraphs.at(-1).push({run:line,...(seg.type==='CODE'?{style:{typeface:'Consolas'}}:{})});});
  }
 }
 return paragraphs.map(runs=>({runs: runs.length?runs:[{run:''}],spaceBefore:0,spaceAfter:0}));
}
for(const o of manifest.objects.filter(o=>o.change)){
 const slide=p.slides.items[o.slide-1];let shape;
 if(o.kind==='shape'){
  shape=slide.shapes.items.find(x=>x.name===o.name);
  const b=spec.slides[o.slide-1].blocks.find(b=>'s'+String(o.slide).padStart(2,'0')+'_body_'+b.key===o.name&&b.kind==='text');
  if(!shape){
   if(!o.new)throw Error('Missing source shape '+o.name);
   shape=slide.shapes.add({geometry:'textbox',name:o.name,position:{left:b.x*96,top:b.y*96,width:b.w*96,height:b.h*96},fill:'none',line:{fill:'none',width:0}});
   shape.text.style={typeface:b.font,fontSize:b.size*96/72,color:'#000000',alignment:'left',verticalAlignment:'middle',insets:0,autoFit:'none',wrap:'none',lineSpacing:b.line_spacing??1};
  }else if(b&&o.slide===12){
   shape.position={left:b.x*96,top:b.y*96,width:b.w*96,height:b.h*96};
  }
  if(o.segments.some(s=>s.type==='MATH')){
   if(o.layoutReplacement){
    const seg=o.segments[0];shape.text.set([{runs:[math(seg,o)],spaceBefore:0,spaceAfter:0}]);
    changes.push({slide:o.slide,name:o.name,kind:'shape',new:true});continue;
   }
   const source=sourceLayouts[o.slide-1].elements.find(e=>e.name===o.name),pos=source.position,style=source.style,size=Number(style.fontSize)||16,bold=!!style.bold,font=style.typeface??'Roboto';
   const lineCount=o.text.split('\n').length,lineH=size*1.20,totalH=lineH*lineCount,startY=pos.top+(pos.height-totalH)/2;
   let x=pos.left,line=0,fragmentIndex=0;
   for(const seg of o.segments){
    const parts=seg.text.split('\n');
    for(const [j,text] of parts.entries()){
     if(j){line++;x=pos.left;}if(!text)continue;
     const typeface=seg.type==='CODE'?'Consolas':seg.type==='MATH'?'Cambria Math':font;
     let run,display=text;
     const name=o.name+'__'+seg.type.toLowerCase()+'_'+String(++fragmentIndex).padStart(2,'0');
     if(seg.type==='MATH'){run=math(seg,o,name);display=maths.at(-1).displayText;}
     ctx.font=`${bold?'bold ':''}${size}px "${typeface}"`;
     const width=seg.type==='MATH'?ctx.measureText(display).width*1.13+4:ctx.measureText(text).width+.15;
     const fragment=slide.shapes.add({geometry:'textbox',name,position:{left:x,top:startY+line*lineH,width,height:lineH},fill:'none',line:{fill:'none',width:0}});
     fragment.text.style={typeface,fontSize:size,bold,color:'#000000',alignment:'left',verticalAlignment:'middle',insets:0,autoFit:'none',wrap:'none'};
     fragment.text.set([{runs:[run??{run:text}],spaceBefore:0,spaceAfter:0}]);
     changes.push({slide:o.slide,name,kind:'shape',new:true,owner:o.name});
     fragments.push({slide:o.slide,name,owner:o.name,type:seg.type,text,displayText:display,position:{x,y:startY+line*lineH,w:width,h:lineH},font:typeface,fontSize:size});
     x+=width;
    }
   }
   removed.push({slide:o.slide,name:o.name});
   continue;
  }
  shape.text.set(rich(o));
  changes.push({slide:o.slide,name:o.name,kind:o.kind,new:!!o.new});
 }else{
  const table=slide.tables.items.find(x=>x.name===o.name);if(!table)throw Error('Missing table '+o.name);
  table.getCell(o.row,o.column).text.set(rich(o));
  if(!changes.some(x=>x.slide===o.slide&&x.name===o.name))changes.push({slide:o.slide,name:o.name,kind:'table'});
 }
}
await (await PresentationFile.exportPptx(p)).save(path.join(stage,'authored.pptx'));
await fs.writeFile(path.join(stage,'changes.json'),JSON.stringify({changes,maths,fragments,removeShapes:[...removed,...(manifest.layoutReplacementRemovals??[]),{slide:12,name:'s12_rule_records'},{slide:12,name:'s12_rule_graph'}]},null,2));
await fs.writeFile(path.join(stage,'latex-parse.json'),JSON.stringify({ok:true,checked:maths.length,maths},null,2));
console.log(JSON.stringify({ok:true,revision:rev,editedObjects:changes.length,mathSpans:maths.length,fontsVerified:['Prata','Roboto','Consolas','Cambria Math']}));
