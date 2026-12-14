import fs from 'node:fs/promises';import path from 'node:path';import {fileURLToPath,pathToFileURL} from 'node:url';
import {FileBlob,PresentationFile} from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),rev=process.argv[2]??'r1',stage=path.join(root,'.build',rev);
const S='C:/Users/Cuong/.codex/plugins/cache/openai-primary-runtime/presentations/26.1020.11127/skills/presentations';
process.env.RUNTIME_NODE_MODULES='C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const {finalizePresentation}=await import(pathToFileURL(path.join(S,'container_tools/artifact_tool_utils.mjs')).href);
await fs.mkdir(path.join(stage,'output'),{recursive:true});
const result=await finalizePresentation({workspaceDir:root,candidatePath:path.join(stage,'candidate.pptx'),finalPath:path.join(stage,'output/finalized.pptx'),pythonExecutable:'C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',integrityValidatorPath:path.join(S,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(S,'container_tools/inspect_presentation_layout_geometry.py'),layoutArgs:['--expected-slide-size-emu','9144000,5143500','--validate-heading-fit',...[3,5,6,13,14].flatMap(x=>['--require-native-table-slide',String(x)])],explicitTotalSlideCount:15,requiredNativeTableOwnerSlides:[3,5,6,13,14],fontPolicy:{basis:'design',families:['Prata','Roboto','Consolas','Cambria Math']},verifyArtifactToolImport:true,receiptPath:path.join(stage,'finalizer-validation.json')});
console.log(JSON.stringify({finalized:result.finalPath,package:result.packageIntegrity,presentationLayout:result.presentationLayout}));
const p=await PresentationFile.importPptx(await FileBlob.load(result.finalPath));
const dir=path.join(stage,'renders');await fs.mkdir(dir,{recursive:true});
for(const [i,s] of p.slides.items.entries()){
 const stem=`slide-${String(i+1).padStart(2,'0')}`;const blob=await p.export({slide:s,format:'png',scale:2});await fs.writeFile(path.join(dir,stem+'.png'),new Uint8Array(await blob.arrayBuffer()));
 await fs.writeFile(path.join(dir,stem+'.layout.json'),await (await s.export({format:'layout',detail:'full'})).text());console.log('Rendered final',i+1);
}
await fs.writeFile(path.join(root,'.build/current-build.json'),JSON.stringify({revision:rev,pptx:result.finalPath,renderDir:dir,slides:15},null,2));
