import fs from 'node:fs/promises';import path from 'node:path';import {fileURLToPath,pathToFileURL} from 'node:url';
import {FileBlob,PresentationFile} from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),rev=process.argv[2]??'r1',stage=path.join(root,'.build',rev);
process.env.RUNTIME_NODE_MODULES='C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const SKILL='C:/Users/Cuong/.codex/plugins/cache/openai-primary-runtime/presentations/26.1020.11127/skills/presentations';
const {finalizePresentation}=await import(pathToFileURL(path.join(SKILL,'container_tools/artifact_tool_utils.mjs')).href);
const candidate=path.join(stage,'cli.pptx'),final=path.join(stage,'output/finalized.pptx');
await fs.mkdir(path.dirname(final),{recursive:true});
const frames=JSON.parse(await fs.readFile(path.join(root,'slide-list.json'),'utf8')).frames;
const tableOwners=frames.filter(f=>f.tables.length).map(f=>f.slide);
const result=await finalizePresentation({workspaceDir:root,candidatePath:candidate,finalPath:final,pythonExecutable:'C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',integrityValidatorPath:path.join(SKILL,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(SKILL,'container_tools/inspect_presentation_layout_geometry.py'),layoutArgs:['--expected-slide-size-emu','9144000,5143500','--validate-heading-fit',...tableOwners.flatMap(n=>['--require-native-table-slide',String(n)])],explicitTotalSlideCount:frames.length,requiredNativeTableOwnerSlides:tableOwners,fontPolicy:{basis:'user_request',families:['Prata','Roboto']},verifyArtifactToolImport:true,receiptPath:path.join(stage,'finalizer-validation.json')});
console.log('Finalizer',JSON.stringify(result));
const p=await PresentationFile.importPptx(await FileBlob.load(final));
await fs.mkdir(path.join(stage,'renders'),{recursive:true});
for(const [i,s] of p.slides.items.entries()){
 const stem=`slide-${String(i+1).padStart(2,'0')}`;
 const blob=await p.export({slide:s,format:'png',scale:2});await fs.writeFile(path.join(stage,'renders',stem+'.png'),new Uint8Array(await blob.arrayBuffer()));
 const layout=await s.export({format:'layout',detail:'full'});await fs.writeFile(path.join(stage,'renders',stem+'.layout.json'),await layout.text());
 console.log('Rendered exported final',i+1);
}
await fs.writeFile(path.join(root,'.build/current-build.json'),JSON.stringify({revision:rev,pptx:final,renderDir:path.join(stage,'renders'),slides:frames.length,receipt:path.join(stage,'finalizer-validation.json')},null,2));
