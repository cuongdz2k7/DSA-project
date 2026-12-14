import {FileBlob,PresentationFile} from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
const require=createRequire('C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/package.json');
const {FontLibrary}=require('skia-canvas');
const p=await PresentationFile.importPptx(await FileBlob.load(fileURLToPath(new URL('../base_template.pptx',import.meta.url))));
console.log(JSON.stringify({slides:p.slides.items.length,masters:p.masters.items.map(x=>({id:x.id,name:x.name})),layouts:p.layouts.items.map(x=>({id:x.id,name:x.name,ph:x.placeholders.summary()})),fonts:FontLibrary.families.filter(x=>/Prata|Roboto|Consolas/i.test(x))},null,2));
