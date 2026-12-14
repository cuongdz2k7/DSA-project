import {FileBlob,PresentationFile} from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
import fs from 'node:fs/promises';
const src='C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v3/math-svg-slide15-pilot/.build/diagnostic-green-fallback.pptx';
const out='C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v3/math-svg-slide15-pilot/.build/diagnostic-render.png';
const p=await PresentationFile.importPptx(await FileBlob.load(src));const png=await p.export({slide:p.slides.items[14],format:'png',scale:2});await fs.writeFile(out,new Uint8Array(await png.arrayBuffer()));console.log(out);
