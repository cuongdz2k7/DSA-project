import fs from 'node:fs/promises';
import { FileBlob, PresentationFile } from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root = new URL('./', import.meta.url);
const p = await PresentationFile.importPptx(await FileBlob.load('C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/templates/Invoice Theme for SME by Slidesgo.pptx'));
await fs.mkdir(new URL('slide_screenshots/', root), { recursive: true });
console.log('Imported slides', p.slides.items.length);
for (const [i, slide] of p.slides.items.entries()) {
  const blob = await p.export({slide, format:'png', scale:1.5});
  await fs.writeFile(new URL(`slide_screenshots/slide_${String(i+1).padStart(3,'0')}.png`,root),new Uint8Array(await blob.arrayBuffer()));
  console.log('Rendered', i+1);
}
