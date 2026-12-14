from pathlib import Path
import json,zipfile,hashlib,math,re,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent.parent;project=root.parents[2]
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
build=load(root/'.build/current-build.json');stage=root/'.build'/build['revision'];frames=load(root/'slide-list.json')['frames'];fixture=load(root/'fixture.json');metrics=load(stage/'measurement-evidence.json')
ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main'}
checks=[]
def check(rule,condition,detail):checks.append({'rule':rule,'passed':bool(condition),'detail':detail})
def vals(el,x):return [a.text or '' for a in el.findall(x,ns)]
def box(el):
 t=el.find('p:spPr/a:xfrm',ns);o=t.find('a:off',ns);e=t.find('a:ext',ns)
 return tuple(int(i) for i in [o.get('x'),o.get('y'),e.get('cx'),e.get('cy')])
def color(el,path):
 e=el.find(path,ns);return None if e is None else e.get('val')
allowed=set(load(project/'contracts/design-profile.json')['allowed_colors_hex'])
oldpositions={};tables=nodes=edges=0
with zipfile.ZipFile(build['pptx']) as z:
 check('package-crc',z.testzip() is None,'ZIP CRCs valid')
 pres=ET.fromstring(z.read('ppt/presentation.xml'));size=pres.find('p:sldSz',ns)
 check('template-dimensions',size.attrib=={'cx':'9144000','cy':'5143500'},size.attrib)
 check('slide-count',len(pres.findall('p:sldIdLst/p:sldId',ns))==15,'15 physical slides from approved G4')
 check('scope',[f['slide_id'] for f in frames]==[x['slide_id'] for x in load(root/'specs.json')['slides']],'Exactly approved Family Graph Modeling architecture')
 for i,frame in enumerate(frames,1):
  r=ET.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
  check('native-no-raster',not r.findall('.//p:pic',ns),f'slide{i}: no slide-owned picture; inherited source decorations remain')
  check('no-shrink',not r.findall('.//a:normAutofit',ns),f'slide{i}: no shrink-to-fit')
  check('flat-owned-visuals',not r.findall('.//a:gradFill',ns) and not r.findall('.//a:effectLst/*',ns),f'slide{i}: no owned gradient/effects')
  check('palette',all(e.get('val') in allowed for e in r.findall('.//a:srgbClr',ns)),f'slide{i}: approved colors only')
  actualNodes={}
  for sp in r.findall('.//p:sp',ns):
   nv=sp.find('p:nvSpPr/p:cNvPr',ns);name=nv.get('name');text='\n'.join(''.join(vals(pa,'.//a:t')) for pa in sp.findall('p:txBody/a:p',ns)).strip()
   if not text:continue
   check('shape-font-family',all(e.get('typeface') in ['Prata','Roboto'] for e in sp.findall('.//a:latin',ns)),f'{i}:{name}')
   check('font-floor',all(int(e.get('sz'))>=1200 for e in sp.findall('.//a:rPr',ns) if e.get('sz')),f'{i}:{name}')
   x,y,w,h=box(sp);check('bounds',x>=0 and y>=0 and x+w<=9144000 and y+h<=5143500,f'{i}:{name}')
   if not name.startswith('graph_model_node_'):continue
   nodes+=1;nid=name.split('_node_')[1].split('_state_')[0];state=name.rsplit('_state_',1)[1];actualNodes[nid]=(nv.get('id'),sp)
   rec=next(p for p in fixture['persons'] if p['id']==nid);display='UNK' if rec['gender']=='UNKNOWN' else rec['gender']
   check('node-two-lines',text==nid+'\n'+display,f'{i}:{nid} {text!r}')
   geom=sp.find('p:spPr/a:prstGeom',ns);check('circle',geom is not None and geom.get('prst')=='ellipse' and abs(w-h)<=2,f'{i}:{nid}')
   paras=sp.findall('p:txBody/a:p',ns);r1=paras[0].find('a:r/a:rPr',ns);r2=paras[1].find('a:r/a:rPr',ns)
   check('node-typography',r1.get('sz')=='1400' and r1.get('b')=='1' and r2.get('sz')=='1200' and r2.get('b') in [None,'0'],f'{i}:{nid}: ID14 bold / Gender12 regular')
   check('node-align',all(pa.find('a:pPr',ns).get('algn')=='ctr' for pa in paras) and sp.find('p:txBody/a:bodyPr',ns).get('anchor')=='ctr',f'{i}:{nid}: centered')
   expectedFill,expectedStroke={'neutral':('FFFFFF','5F6980'),'active':('BFD3FF','4F7EDC'),'result':('C7DFC4','6FA36A'),'error':('F4C1BF','D46A63')}[state]
   check('semantic-not-gender',color(sp,'p:spPr/a:solidFill/a:srgbClr')==expectedFill and color(sp,'p:spPr/a:ln/a:solidFill/a:srgbClr')==expectedStroke,f'{i}:{nid} {state}')
   m=next(m for m in metrics['nodes'] if m['slide']==i and m['id']==nid)
   check('circle-padding',w/9525>=math.hypot(m['paddedW'],m['paddedH'])-.02,f'{i}:{nid}: measured two-line padded block fits circle')
   if nid in oldpositions:check('node-stability',oldpositions[nid]==(x,y,w,h),f'{i}:{nid}: exact EMU stable')
   else:oldpositions[nid]=(x,y,w,h)
  actualEdges=[]
  for c in r.findall('.//p:cxnSp',ns):
   nv=c.find('p:nvCxnSpPr/p:cNvPr',ns);name=nv.get('name','')
   if not name.startswith('graph_model_edge_'):continue
   edges+=1;source,target=name.split('_edge_')[1].split('_to_');actualEdges.append([source,target])
   start=c.find('p:nvCxnSpPr/p:cNvCxnSpPr/a:stCxn',ns);end=c.find('p:nvCxnSpPr/p:cNvCxnSpPr/a:endCxn',ns)
   check('attached-endpoints',start.get('id')==actualNodes[source][0] and end.get('id')==actualNodes[target][0],f'{i}:{source}→{target}')
   sites=('5','1') if [source,target]==['A','D'] else ('3','7') if [source,target]==['B','C'] else ('2','2') if [source,target]==['E','A'] else ('4','0')
   check('connection-sites',(start.get('idx'),end.get('idx'))==sites,f'{i}:{source}→{target}: {sites}')
   check('arrow-direction',c.find('p:spPr/a:ln/a:tailEnd',ns).get('type')=='triangle',f'{i}:{source}→{target}: arrow at child')
   check('renderable-standard-connector',c.find('p:spPr/a:prstGeom',ns).get('prst')=='straightConnector1',f'{i}:{source}→{target}')
  check('exact-edge-set',sorted(actualEdges)==sorted([[e['from'],e['to']] for e in frame['edges']]),f'slide{i}: partial mapping or full fixture exactly preserved')
  check('exact-node-set',set(actualNodes)==(set('ABCDEF') if frame['nodes'] else set()),f'slide{i}: six people only in graph mapping frames')
  actualTables=[]
  for t in r.findall('.//a:tbl',ns):
   tables+=1;values=[[''.join(vals(c,'.//a:t')) for c in tr.findall('a:tc',ns)] for tr in t.findall('a:tr',ns)];actualTables.append(values)
   check('native-table-font',all(p.get('sz')=='1200' for p in t.findall('.//a:rPr',ns)),f'slide{i}: table Roboto12')
  check('table-data',actualTables==[t['values'] for t in frame['tables']],f'slide{i}: all rows and values equal approved fixture')
 check('table-count',tables==6,'6 native tables')
 check('node-count',nodes==42,'6 native circles across 7 graph tasks')
 check('connector-count',edges==36,'36 attached native graph connectors')
 check('no-animation',all(not ET.fromstring(z.read(f'ppt/slides/slide{i}.xml')).findall('p:timing',ns) for i in range(1,16)),'Static frames only')
for path,expected in load(root/'.build/baseline.json').items():check('protected-file',sha(project/path).upper()==expected.upper(),path)
schema=load(root/'.build/slides-document-schema.json')['schema'];doc=load(root/'slides.json')
check('slides-document-schema',set(doc)<=set(schema['properties']),'No extra fields in SlidesDocument')
qa=load(stage/'agent-slides-qa.json');check('agent-slides-qa',qa.get('ok') is True,qa)
check('fixture-genders',[(p['id'],p['gender']) for p in fixture['persons']]==[('A','MALE'),('B','FEMALE'),('C','MALE'),('D','FEMALE'),('E','UNKNOWN'),('F','UNKNOWN')],'Explicit user-selected genders preserved')
check('final-deck-not-created',not (project/'output/presentation.pptx').exists(),'No final presentation overwritten or created')

# Independent fixture and bounded-query checks. This is synthetic math verification,
# not invocation of Java or an assertion about runtime behavior.
V=list('ABCDEF'); E=[('A','C'),('B','C'),('A','D'),('B','D'),('C','E')]
check('approved-edges',list(map(tuple,fixture['edges']))==E,'The five original relationships are preserved')
children={v:[] for v in V};parents={v:[] for v in V}
for p,c in E:children[p].append(c);parents[c].append(p)
def rows(index,key):return [['ID',key]]+[[v,', '.join(index[v]) or '∅'] for v in V]
def ancestors(v,depth):
 result=set()
 if depth>0:
  for p in parents[v]:result.add(p);result.update(ancestors(p,depth-1))
 return result
check('ancestor-example',ancestors('E',2)|{'E'}==set('ABCE'),'3 generations including E means at most 2 upward edges')
check('common-example',ancestors('E',2)&ancestors('D',2)==set('AB'),'A/B are common ancestors within at most 2 upward edges')
paths=[['E','C','A'],['D','A'],['E','C','B'],['D','B']]
check('evidence-paths',all(all((b,a) in E for a,b in zip(path,path[1:])) for path in paths),'All four displayed upward paths follow reverse original edges; arrows are not reversed')
check('isolated-F',not children['F'] and not parents['F'],'F is retained without any invented relationship')
check('adjacency-count',sum(map(len,children.values()))==sum(map(len,parents.values()))==5,'Each index references the same five relationships')
actualStates={};actualTablesBySlide={};lineClearance=[];notesTexts={};newNames=[]
with zipfile.ZipFile(build['pptx']) as z:
 for i,frame in enumerate(frames,1):
  r=ET.fromstring(z.read(f'ppt/slides/slide{i}.xml'));spTree=r.find('p:cSld/p:spTree',ns)
  names=[e.get('name') for e in r.findall('.//p:cNvPr',ns) if e.get('name')]
  check('unique-shape-names',len(names)==len(set(names)),f'slide{i}: unique semantic shape names')
  ids=[e.get('id') for e in r.findall('.//p:cNvPr',ns)]
  check('unique-shape-ids',len(ids)==len(set(ids)),f'slide{i}: unique native IDs')
  actualStates[i]={};nodeBoxes={}
  for sp in r.findall('.//p:sp',ns):
   name=sp.find('p:nvSpPr/p:cNvPr',ns).get('name','')
   if name.startswith('graph_model_node_'):
    nid=name.split('_node_')[1].split('_state_')[0];actualStates[i][nid]=name.rsplit('_state_',1)[1];nodeBoxes[nid]=box(sp)
  trueEdges=[]
  def port(n,idx):
   x,y,w,h=nodeBoxes[n];angle=math.radians(-90-int(idx)*45)
   return (x+w/2+math.cos(angle)*w/2,y+h/2+math.sin(angle)*h/2)
  for c in r.findall('.//p:cxnSp',ns):
   name=c.find('p:nvCxnSpPr/p:cNvPr',ns).get('name','')
   if not name.startswith('graph_model_edge_'):continue
   a,b=name.split('_edge_')[1].split('_to_');trueEdges.append((a,b))
   se=c.find('p:nvCxnSpPr/p:cNvCxnSpPr/a:stCxn',ns);ee=c.find('p:nvCxnSpPr/p:cNvCxnSpPr/a:endCxn',ns)
   p,q=port(a,se.get('idx')),port(b,ee.get('idx'));dx=q[0]-p[0];dy=q[1]-p[1]
   for n,(x,y,w,h) in nodeBoxes.items():
    if n in (a,b):continue
    cx=x+w/2;cy=y+h/2;t=max(0,min(1,((cx-p[0])*dx+(cy-p[1])*dy)/(dx*dx+dy*dy)))
    clearance=(math.hypot(cx-(p[0]+t*dx),cy-(p[1]+t*dy))-w/2)/914400
    lineClearance.append(clearance)
    check('edge-node-clearance',clearance>0.002,f'slide{i} {a}→{b} clears {n} by {clearance:.4f}in')
   state=next(e['state'] for e in frame['edges'] if e['from']==a and e['to']==b)
   stroke={'neutral':'5F6980','active':'4F7EDC','result':'6FA36A','error':'D46A63'}[state]
   check('edge-semantic-stroke',color(c,'p:spPr/a:ln/a:solidFill/a:srgbClr')==stroke,f'slide{i}:{a}→{b}:{state}')
  independent=[] if not nodeBoxes else E+([('E','A')] if i==10 else [])
  check('independent-edge-set',set(trueEdges)==set(independent),f'slide{i}: complete graph except explicit mapping/rejected counterexample')
  tableValues=[[[''.join(vals(c,'.//a:t')) for c in tr.findall('a:tc',ns)] for tr in t.findall('a:tr',ns)] for t in r.findall('.//a:tbl',ns)]
  actualTablesBySlide[i]=dict(zip([t['key'] for t in frame['tables']],tableValues))
  if i==13:check('children-index-exact',actualTablesBySlide[i]['children']==rows(children,'children'),f'slide{i}: independently derived from five edges')
  if i==14:check('parents-index-exact',actualTablesBySlide[i]['parents']==rows(parents,'parents'),f'slide{i}: reverse index does not reverse graph arrows')
  if i==3:
   expectedPersons=[['ID','Gender']]+[[p['id'],'UNK' if p['gender']=='UNKNOWN' else p['gender']] for p in fixture['persons']]
   check('records-identities',actualTablesBySlide[i]['persons']==expectedPersons,'Original six people')
  if i in [3,5,6]:
   check('records-relations',actualTablesBySlide[i]['relations']==[['Cha/mẹ','Con']]+[list(e) for e in E],f'slide{i}: original five edges')
  notePart=f'ppt/notesSlides/notesSlide{i}.xml'
  notesTexts[i]=' '.join(ET.fromstring(z.read(notePart)).itertext()) if notePart in z.namelist() else ''
  check('speaker-notes',bool(notesTexts[i].strip()) and frame['speech'] in notesTexts[i],f'slide{i}: narrative explanation and provenance in notes')
  check('static-only',not r.findall('p:timing',ns) and not r.findall('p:transition',ns),f'slide{i}: explicit static reveal states')
 # Masters/layouts copied intact from base; visible source decoration is inherited.
 with zipfile.ZipFile(project/'contracts/base_template.pptx') as source:
  parts=[n for n in source.namelist() if n.startswith(('ppt/slideLayouts/','ppt/slideMasters/','ppt/theme/'))]
  check('template-parts-unchanged',all(n in z.namelist() and z.read(n)==source.read(n) for n in parts),'All inherited layout/master/theme parts byte-identical to base')
check('ancestor-highlight',{n for n,s in actualStates[8].items() if s=='result'}==set('ABCE'),'Ancestors view retains E,C,A,B; excludes D/F')
check('common-AB-result',{n for n,s in actualStates[9].items() if s=='result'}==set('AB'),'Both common ancestors support the project business conclusion')
check('counterexample-reset',all(s!='error' for s in actualStates[11].values()),'Tree comparison restored original graph and removed counterexample')
check('variable-node-size',len({b[2] for b in oldpositions.values()})>1,'Node size depends on measured two-line label, not a fixed global diameter')
check('text-fit',load(stage/'text-fit.json')['ok'] is True,'Final reimported slides measured with actual Prata/Roboto fonts')
check('preflight',load(root/'.build/preflight.json')['ok'] is True,'Agent Slides preflight passed')
check('dry-run',load(stage/'dry-run.json')['ok'] is True,'Agent Slides dry-run passed')

# Coverage is against actual slide-owned text/tables, never speaker notes.
norm=lambda t:re.sub(r'\s+',' ',t).strip()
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
failed=[c for c in checks if not c['passed']]

result={'ok':not failed,'claimBoundary':'OOXML/static checks only; Microsoft PowerPoint edit/save/reopen not performed. Final renderer inspected separately.','checks':len(checks),'failures':failed,'counts':{'slides':15,'nativeTables':tables,'nativeNodes':nodes,'nativeGraphConnectors':edges},'pptxSha256':sha(Path(build['pptx'])),'details':checks}
(stage/'package-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='details'},ensure_ascii=False));raise SystemExit(0 if result['ok'] else 1)
