from pathlib import Path
import json,zipfile,hashlib,math,xml.etree.ElementTree as ET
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
 check('slide-count',len(pres.findall('p:sldIdLst/p:sldId',ns))==8,'8 prototype frames, N1–N3 only')
 check('scope',set(f['step'] for f in frames)=={'N1','N2','N3'},'No N4–N9 frames')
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
   expectedFill='BFD3FF' if state=='active' else 'FFFFFF';expectedStroke='4F7EDC' if state=='active' else '5F6980'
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
   sites=('5','1') if [source,target]==['A','D'] else ('3','7') if [source,target]==['B','C'] else ('4','0')
   check('connection-sites',(start.get('idx'),end.get('idx'))==sites,f'{i}:{source}→{target}: {sites}')
   check('arrow-direction',c.find('p:spPr/a:ln/a:tailEnd',ns).get('type')=='triangle',f'{i}:{source}→{target}: arrow at child')
   check('renderable-standard-connector',c.find('p:spPr/a:prstGeom',ns).get('prst')=='straightConnector1',f'{i}:{source}→{target}')
  check('exact-edge-set',sorted(actualEdges)==sorted([[e['from'],e['to']] for e in frame['edges']]),f'slide{i}: partial mapping or full fixture exactly preserved')
  check('exact-node-set',set(actualNodes)==(set('ABCDEF') if frame['step']=='N3' else set()),f'slide{i}: six people only in graph mapping frames')
  actualTables=[]
  for t in r.findall('.//a:tbl',ns):
   tables+=1;values=[[''.join(vals(c,'.//a:t')) for c in tr.findall('a:tc',ns)] for tr in t.findall('a:tr',ns)];actualTables.append(values)
   check('native-table-font',all(p.get('sz')=='1200' for p in t.findall('.//a:rPr',ns)),f'slide{i}: table Roboto12')
  check('table-data',actualTables==[t['values'] for t in frame['tables']],f'slide{i}: all rows and values equal approved fixture')
 check('table-count',tables==13,'13 native tables')
 check('node-count',nodes==18,'6 native circles across 3 mapping frames')
 check('connector-count',edges==6,'one mapping connector + five complete graph connectors')
 check('no-animation',all(not ET.fromstring(z.read(f'ppt/slides/slide{i}.xml')).findall('p:timing',ns) for i in range(1,9)),'Static frames only')
for p in load(root/'.build/baseline.json'):check('protected-file',sha(project/p['path']).upper()==p['sha256'].upper(),p['path'])
schema=load(root/'.build/slides-document-schema.json')['schema'];doc=load(root/'slides.json')
check('slides-document-schema',set(doc)<=set(schema['properties']),'No extra fields in SlidesDocument')
qa=load(stage/'agent-slides-qa.json');check('agent-slides-qa',qa.get('ok') is True,qa)
check('fixture-genders',[(p['id'],p['gender']) for p in fixture['persons']]==[('A','MALE'),('B','FEMALE'),('C','MALE'),('D','FEMALE'),('E','UNKNOWN'),('F','UNKNOWN')],'Explicit user-selected genders preserved')
check('final-deck-not-created',not (project/'output/presentation.pptx').exists(),'No final presentation overwritten or created')
failed=[c for c in checks if not c['passed']]
result={'ok':not failed,'claimBoundary':'OOXML/static checks only; Microsoft PowerPoint edit/save/reopen not performed. Final renderer inspected separately.','checks':len(checks),'failures':failed,'counts':{'slides':8,'nativeTables':tables,'nativeNodes':nodes,'nativeGraphConnectors':edges},'pptxSha256':sha(Path(build['pptx'])),'details':checks}
(stage/'package-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='details'},ensure_ascii=False));raise SystemExit(0 if result['ok'] else 1)
