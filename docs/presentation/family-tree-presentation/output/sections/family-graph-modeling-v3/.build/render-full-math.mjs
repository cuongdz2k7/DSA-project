import { FileBlob, PresentationFile } from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
import fs from 'node:fs/promises';
const root='C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v3';
const src=`${root}/math-svg-full-deck-v1/presentation-latex-svg-v1.pptx`;
const p=await PresentationFile.importPptx(await FileBlob.load(src));
const dir=`${root}/math-svg-full-deck-v1/rendered`;
await fs.mkdir(dir,{recursive:true});
for(let i=0;i<p.slides.items.length;i++){
 const png=await p.export({slide:p.slides.items[i],format:'png',scale:1});
 await fs.writeFile(`${dir}/slide-${String(i+1).padStart(2,'0')}.png`,new Uint8Array(await png.arrayBuffer()));
}
console.log(JSON.stringify({source:src,engine:'ArtifactTool',slides:p.slides.items.length,output:dir}));
