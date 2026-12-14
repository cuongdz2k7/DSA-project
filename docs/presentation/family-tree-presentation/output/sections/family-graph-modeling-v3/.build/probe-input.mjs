import * as a from 'file:///C:/Users/Cuong/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
console.log('isMathRunInput',a.isMathRunInput.toString());console.log('isLatexMathInput',a.isLatexMathInput.toString());
console.log('mathFromLatex-signature',a.mathFromLatex.toString().slice(0,1300));
try{console.log('mathFromLatex',JSON.stringify(a.mathFromLatex({latex:'G=(V,E)'})));}catch(e){console.log('Probe error',e.message);}
console.log('mathCreate',a.createMath.toString().slice(0,1800));
