import {FileBlob,PresentationFile} from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
import fs from 'node:fs/promises';
const src='C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v3/.build/r4/output/finalized.pptx';
const out='C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v3/math-svg-slide15-pilot/renders/before-slide-15.png';
const p=await PresentationFile.importPptx(await FileBlob.load(src));
const slide=p.slides.items[14];
const png=await p.export({slide,format:'png',scale:2});
await fs.writeFile(out,new Uint8Array(await png.arrayBuffer()));
console.log(JSON.stringify({source:src,engine:'ArtifactTool',slide:15,output:out}));
