import { FileBlob, PresentationFile } from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
import fs from 'node:fs/promises';

const root = 'C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/family-tree-presentation/output/sections/family-graph-modeling-v2/math-svg-slide07-pilot';
const src = `${root}/presentation-svg-pilot-textfit.pptx`;
const out = `${root}/renders/after-slide-07-textfit.png`;
const presentation = await PresentationFile.importPptx(await FileBlob.load(src));
if (presentation.slides.items.length !== 15) throw new Error(`Expected 15 slides, got ${presentation.slides.items.length}`);
const png = await presentation.export({ slide: presentation.slides.items[6], format: 'png', scale: 2 });
await fs.writeFile(out, new Uint8Array(await png.arrayBuffer()));
console.log(JSON.stringify({ source: src, engine: 'ArtifactTool', slide: 7, slideCount: presentation.slides.items.length, output: out }));
