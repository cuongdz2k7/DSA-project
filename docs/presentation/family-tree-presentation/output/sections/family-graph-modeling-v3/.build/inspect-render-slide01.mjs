import { FileBlob, PresentationFile } from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
import fs from 'node:fs/promises';
const src='C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v3/math-svg-full-deck-v1/presentation-latex-svg-v1.pptx';
const out='C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v3/writing-test-v1/renders/before-slide-01.png';
const p=await PresentationFile.importPptx(await FileBlob.load(src));
const result=await p.inspect({kind:'slide,textbox,shape',search:'Quan hệ gián tiếp cần được kiểm tra',maxChars:4000});
console.log(result.ndjson);
const png=await p.export({slide:p.slides.items[0],format:'png',scale:1}); await fs.writeFile(out,new Uint8Array(await png.arrayBuffer()));
console.log(JSON.stringify({slides:p.slides.items.length,render:out,engine:'ArtifactTool'}));
