import { FileBlob, PresentationFile } from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
import fs from 'node:fs/promises';
const root='C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v3/writing-rules-v2';
const src='C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v3/writing-test-v1/family-graph-modeling-writing-test-v1.pptx';
const p=await PresentationFile.importPptx(await FileBlob.load(src));
await fs.mkdir(`${root}/renders/before`,{recursive:true});
for(let i=0;i<p.slides.items.length;i++){const png=await p.export({slide:p.slides.items[i],format:'png',scale:1});await fs.writeFile(`${root}/renders/before/slide-${String(i+1).padStart(2,'0')}.png`,new Uint8Array(await png.arrayBuffer()));}
console.log(JSON.stringify({slides:p.slides.items.length,source:src}));
