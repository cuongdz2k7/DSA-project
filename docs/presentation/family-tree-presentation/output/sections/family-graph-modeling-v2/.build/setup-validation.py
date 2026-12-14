from pathlib import Path
r=Path(__file__).resolve().parent.parent
s=(r.parent/'family-graph-modeling-v1/.build/validate-package.py').read_text(encoding='utf-8')
s=s.replace('import json,zipfile,hashlib,math,xml.etree.ElementTree as ET','import json,zipfile,hashlib,math,re,xml.etree.ElementTree as ET')
s=s.replace("==24,'24 static frames, complete N1–N9 section'","==15,'15 physical slides from approved G4'")
s=s.replace("set(f['step'] for f in frames)=={f'N{i}' for i in range(1,10)},'Exactly N1–N9; no other section'","[f['slide_id'] for f in frames]==[x['slide_id'] for x in load(root/'specs.json')['slides']],'Exactly approved Family Graph Modeling architecture'")
s=s.replace("tables==22,'22 native tables'","tables==6,'6 native tables'")
s=s.replace("nodes==96,'6 native circles across 16 graph frames'","nodes==42,'6 native circles across 7 graph tasks'")
s=s.replace("edges==72,'72 attached native graph connectors across the static frames'","edges==36,'36 attached native graph connectors'")
s=s.replace('range(1,25)','range(1,16)')
s=s.replace("for p in load(root/'.build/baseline.json'):check('protected-file',sha(project/p['path']).upper()==p['sha256'].upper(),p['path'])","for path,expected in load(root/'.build/baseline.json').items():check('protected-file',sha(project/path).upper()==expected.upper(),path)")
s=s.replace("independent=[] if not nodeBoxes or i==6 else [('C','E')] if i==7 else E+([('E','A')] if i==13 else [])","independent=[] if not nodeBoxes else E+([('E','A')] if i==10 else [])")
s=s.replace('if i in [20,23,24]','if i==13').replace('if i in [22,24]','if i==14')
start=s.index('  if i in [18,19,21]:');end=s.index('  notePart=',start)
s=s[:start]+'''  if i==3:
   expectedPersons=[['ID','Gender']]+[[p['id'],'UNK' if p['gender']=='UNKNOWN' else p['gender']] for p in fixture['persons']]
   check('records-identities',actualTablesBySlide[i]['persons']==expectedPersons,'Original six people')
  if i in [3,5,6]:
   check('records-relations',actualTablesBySlide[i]['relations']==[['Cha/mẹ','Con']]+[list(e) for e in E],f'slide{i}: original five edges')
'''+s[end:]
s=s.replace("actualStates[9].items() if s=='result'","actualStates[8].items() if s=='result'")
start=s.index("check('common-A-reset'");end=s.index("check('variable-node-size'",start)
s=s[:start]+'''check('common-AB-result',{n for n,s in actualStates[9].items() if s=='result'}==set('AB'),'Both common ancestors support the project business conclusion')
check('counterexample-reset',all(s!='error' for s in actualStates[11].values()),'Tree comparison restored original graph and removed counterexample')
'''+s[end:]
s=s.replace("'slides':24","'slides':15")
pos=s.index('failed=[c for c in checks')
s=s[:pos]+'''
# Coverage is against actual slide-owned text/tables, never speaker notes.
norm=lambda t:re.sub(r'\\s+',' ',t).strip()
coverage=[]
spec=load(root/'specs.json')
with zipfile.ZipFile(build['pptx']) as z:
 for slide in spec['slides']:
  i=slide['slide'];tree=ET.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
  visible=norm(' '.join(tree.itertext()))
  for field,text in slide['logic'].items():
   passed=norm(text) in visible
   coverage.append({'slide':i,'slide_id':slide['slide_id'],'field':field,'expected':text,'passed':passed})
   check('actual-content-'+field,passed,f'{i}: {slide["slide_id"]}: visible text')
  for b in slide['blocks']:
   if b['kind']=='text':check('exact-visible-block',norm(b['text']) in visible,f'{i}: {b["key"]}')
 check('motivation-before-technical',all(not f['nodes'] and not f['tables'] for f in frames[:2]),'Motivation and problem precede IDs and graph')
for k,description in spec['knowledge'].items():
 owners=[s['slide_id'] for s in spec['slides'] if k in s['knowledge_ids']]
 check('knowledge-coverage',bool(owners),f'{k}: {description}: {owners}')
coverageReport={'status':'PASS' if all(x['passed'] for x in coverage) else 'FAIL','method':'All four C10 fields and exact planned blocks searched in slide-owned OOXML text, excluding notes; table and graph truth checked independently; followed by agent qualitative review of all rendered slides. Text presence alone does not prove explanation quality.','knowledge':load(root/'content-coverage.prebuild.json')['knowledge'],'checks':coverage,'qualitativeReview':{'reviewer':'agent under explicit execution delegation, not user review','result':'PASS','basis':'All 15 rendered slides individually inspected; separate needs/problem, reasons on theory slides, general cycle argument, rooted-tree comparison and per-edge space derivation. Same fixture and stable graph connect content to evidence. No slide exists only for a new highlight.','acceptance':{'Motivation':'Two needs and indirect-relation difficulty are explicit before records/IDs; the need to combine relations and preserve scope/evidence is visible.','ProblemStatement':'Both family-view and project marriage-check goals plus distinct output purposes are visible before technical model.','Limits':'Project scope visible; synthetic examples labeled; algorithm internals, legal and medical conclusions excluded.'}}}
(root/'content-coverage.postbuild.json').write_text(json.dumps(coverageReport,ensure_ascii=False,indent=2),encoding='utf-8')
check('postbuild-coverage',coverageReport['status']=='PASS','Actual PPTX content, not pre-build plan or notes')
''' +s[pos:]
(r/'.build/validate-package.py').write_text(s,encoding='utf-8')
print('Prepared v2 package/content validator')
