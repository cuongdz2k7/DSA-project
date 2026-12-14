from pathlib import Path
import json,zipfile,hashlib,math,re,datetime,collections,posixpath
from lxml import etree as E
from pptx import Presentation

o=Path(__file__).resolve().parent;c=o.parent;project=c.parent
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main','c':'http://schemas.openxmlformats.org/drawingml/2006/chart'}
result=load(o/'build-result.json');ppt=Path(result['finalPptx']);fixture=load(o/'fixture.json');policy=load(o/'design-system-policy.json');measure=load(o/'measurement-evidence.json')
checks=[];failures=[]
def check(rule,ok,detail):
    row={'rule':rule,'passed':bool(ok),'detail':detail};checks.append(row)
    if not ok:failures.append(row)
def attrs(root,query):return E.fromstring(E.tostring(root)).xpath(query,namespaces=ns)
def texts(root):return ''.join(attrs(root,'.//a:t/text()'))
def paint(root,query):return attrs(root,query)
def contrast(a,b):
    def L(x):
        vals=[int(x[i:i+2],16)/255 for i in [0,2,4]]
        rgb=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in vals]
        return sum(a*b for a,b in zip(rgb,[.2126,.7152,.0722]))
    x,y=sorted([L(a),L(b)]);return (y+.05)/(x+.05)
profile=load(c/'design-profile.json');schema=load(o/'agent-slides-design-profile-schema.json')['schema']
check('D-schema',not set(profile)-set(schema['properties']),'No custom fields in Agent Slides profile; CLI preflight separately loads actual Pydantic schema.')
check('D-palette',set(profile['allowed_colors_hex'])==set(list(policy['base'].values())+[v for s in policy['semantic'].values() for k,v in s.items() if k in ['fill','stroke']]+[policy['neutral_graph_stroke']]),'Exactly 15 allowed colors, no extra token.')
baseline=load(o/'baseline.json')
modified=[a['path'] for a in baseline['contracts_files'] if (project/a['path']).exists() and sha(project/a['path'])!=a['sha256'] and a['path']!='contracts/design-profile.json']
protected=[a['path'] for a in baseline['protected_files'] if not (project/a['path']).exists() or sha(project/a['path'])!=a['sha256']]
check('E-P01',not modified and not protected,{'unexpected_contract_changes':modified,'protected_source_content_deck_output_changes':protected,'template_sha256':sha(project/'templates/template.pptx')})
p=Presentation(ppt)
check('D-G01',len(p.slides)==4 and abs(p.slide_width/914400-10)<1e-6 and abs(p.slide_height/914400-5.625)<1e-6,'Four proof slides, exact source dimensions.')
diameters=[];node_records=[];edge_count=0;table_count=0;chart_count=0;native_tables=[]
with zipfile.ZipFile(ppt) as z:
    check('E-package',z.testzip() is None,'All ZIP CRCs pass.')
    for si,s in enumerate(p.slides,1):
        root=E.fromstring(z.read(f'ppt/slides/slide{si}.xml'))
        check('E-N02',not attrs(root,'.//p:pic'),f'Slide{si}: no slide-owned raster images; inherited source decorations remain separate.')
        check('D-T05',not attrs(root,'.//a:normAutofit'),f'Slide{si}: no shrink-to-fit.')
        localids={str(a.shape_id):a.name for a in s.shapes}
        nodes={}
        for a in s.shapes:
            name=a.name
            if '_node_' in name and name.startswith('graph_'):
                m=re.fullmatch(r'graph_(family|trace)_node_(.+)_state_(\w+)',name)
                graph,nid,state=m.groups();nodes[nid]=a
                check('V-G01',str(a.auto_shape_type).startswith('OVAL') and abs(a.width-a.height)<=2,f'{si}:{name} is a true circle.')
                colors=policy['semantic'][state] if state!='neutral' else {'fill':'FFFFFF','stroke':'5F6980'}
                check('D-C-semantic',attrs(a._element,'./p:spPr/a:solidFill/a:srgbClr/@val')==[colors['fill']] and attrs(a._element,'./p:spPr/a:ln/a:solidFill/a:srgbClr/@val')==[colors['stroke']],f'{si}:{name} exact fill/stroke pair.')
                check('V-G02',not attrs(a._element,'.//a:gradFill | .//a:effectLst/* | .//a:effectDag/* | .//a:scene3d | .//a:sp3d'),f'{si}:{name} flat fill/no effects.')
                runs=[r for para in a.text_frame.paragraphs for r in para.runs if r.text]
                check('D-T03',all(r.font.name=='Roboto' and abs(r.font.size.pt-12)<1e-8 for r in runs),f'{si}:{name}: Roboto12, no14pt exception.')
                rec=next(r for r in measure['nodes'] if r['slide']==si and r['id']==nid)
                actual_d=a.width/9525;need=math.hypot(rec['measured']['width']+2*rec['paddingPx'],rec['measured']['height']+2*rec['paddingPx'])
                check('V-G03',actual_d>=need-.02,{'slide':si,'node':nid,'actual_diameter_px':actual_d,'padded_text_diagonal_px':need,'clearance_px':actual_d-need})
                check('V-G04',a.text==rec['displayLabel'] and (a.text==rec['fullLabel'] or a.text==nid),f'{si}:{nid}: label/short-ID mapping preserved.')
                diameters.append(round(actual_d,3));node_records.append({'slide':si,'graph':graph,'id':nid,'state':state,'text':a.text,'x':a.left,'y':a.top,'w':a.width,'h':a.height})
            elif '_body_code' in name:
                runs=[r for pa in a.text_frame.paragraphs for r in pa.runs if r.text]
                check('D-T04',all(r.font.name=='Consolas' and r.font.size.pt==14 for r in runs),f'{si}:{name}: Consolas14.')
            elif a.has_text_frame:
                expected_font,expected_size=('Prata',30) if name.endswith('_title') else ('Prata',20) if name.endswith('_key_head') else ('Roboto',12)
                runs=[r for pa in a.text_frame.paragraphs for r in pa.runs if r.text]
                check('D-T-role',all(r.font.name==expected_font and r.font.size.pt==expected_size for r in runs),f'{si}:{name}: {expected_font}{expected_size}.')
                if name.endswith('_title'):
                    expected_box=[.7874,.4867,8.4252,.6263]
                    check('D-G01-title',all(abs(getattr(a,k)/914400-v)<.0001 for k,v in zip(['left','top','width','height'],expected_box)),f'{si}:{name}: source title geometry preserved; vertical inset adapted separately.')
            if a.has_table:
                table_count+=1
                vals=[[cell.text for cell in row.cells] for row in a.table.rows]
                expected=measure['slides'][si-1]['tables'][0]['values']
                check('V-T03',vals==expected,f'Slide{si} native table values equal fixture; no rows lost.')
                native_tables.append({'slide':si,'name':name,'values':vals})
                for row in a.table.rows:
                    for cell in row.cells:
                        rr=[r for pa in cell.text_frame.paragraphs for r in pa.runs if r.text]
                        check('D-T-table',all(r.font.name=='Roboto' and r.font.size.pt==12 for r in rr),f'Slide{si}: native table cell Roboto12.')
            if a.has_chart:chart_count+=1
        expected_edges=fixture['family']['edges'] if si==1 else fixture['trace']['edges'] if si in [2,3] else []
        actual_edges=[]
        for a in s.shapes:
            if not a.name.startswith('graph_') or '_edge_' not in a.name:continue
            m=re.fullmatch(r'graph_(family|trace)_edge_(.+)_to_(.+)',a.name);graph,src,dst=m.groups();actual_edges.append([src,dst]);edge_count+=1
            start=attrs(a._element,'./p:nvCxnSpPr/p:cNvCxnSpPr/a:stCxn');end=attrs(a._element,'./p:nvCxnSpPr/p:cNvCxnSpPr/a:endCxn')
            attached=len(start)==len(end)==1 and start[0].get('id')==str(nodes[src].shape_id) and end[0].get('id')==str(nodes[dst].shape_id)
            check('E-N04',attached,f'{si}:{a.name} endpoint IDs refer to exact intended circles.')
            expected_idx=(4,0) if graph=='family' else (6,2)
            check('V-G05',attached and (int(start[0].get('idx')),int(end[0].get('idx')))==expected_idx,f'{si}:{a.name} boundary connection sites correct.')
            check('V-G05-arrow',attrs(a._element,'./p:spPr/a:ln/a:tailEnd/@type')==['triangle'],f'{si}:{a.name}: arrow at target end.')
        check('V-G06',sorted(actual_edges)==sorted(expected_edges),f'Slide{si}: exact edge set preserved.')
        if si in [2,3]:
            snap=fixture['trace']['frames'][si-2]
            check('V-A02',all(next(n for n in node_records if n['slide']==si and n['id']==nid)['state']==state for nid,state in snap['states'].items()),f'Trace{si-1}: state mapping matches snapshot.')
        for e in attrs(root,'.//p:sp/p:spPr/a:gradFill | .//p:cxnSp/p:spPr/a:gradFill'):
            check('V-G02',False,f'Slide{si} owns unexpected gradient.')
    charts=[n for n in z.namelist() if re.search(r'/charts/chart\d+\.xml$',n)]
    check('V-C-native',chart_count==1 and len(charts)==1 and table_count==3,{'charts':chart_count,'tables':table_count})
    for name in charts:
        root=E.fromstring(z.read(name));ser=attrs(root,'.//c:barChart/c:ser')[0]
        cats=attrs(ser,'./c:cat//c:pt/c:v/text()');vals=[float(v) for v in attrs(ser,'./c:val//c:pt/c:v/text()')]
        check('V-C03',cats==fixture['comparison']['categories'] and vals==fixture['comparison']['values'],{'chart_categories':cats,'chart_values':vals})
        check('V-C02',not attrs(root,'.//c:view3D | .//c:bar3DChart | .//a:gradFill | .//a:outerShdw | .//a:innerShdw'),'Native chart has no3D, gradient or shadow.')
        check('V-C01',set(attrs(root,'.//a:srgbClr/@val'))<=set(policy['base'].values()),'Chart uses base palette only; semantic states not used as decorative emphasis.')
        check('V-C-workbook',bool(attrs(root,'.//c:externalData')),'Native chart references embedded literal-data workbook (finalizer verifies cache/workbook).')

trace2={r['id']:(r['x'],r['y'],r['w'],r['h']) for r in node_records if r['slide']==2}
trace3={r['id']:(r['x'],r['y'],r['w'],r['h']) for r in node_records if r['slide']==3}
check('V-A03',trace2==trace3,'Trace node coordinates/sizes exactly stable in exported EMU across frames.')
check('D-G03',len(set(diameters))>1,{'measured_diameters_px':sorted(set(diameters)),'fixed_size_used':False})
check('V-error-fixture',fixture['family']['nodes'][-1]['invalidDate']=='31/02/2000','Error semantic is tied to explicit invalid-date fixture; no graph edge removed.')
try:datetime.datetime.strptime('31/02/2000','%d/%m/%Y');date_invalid=False
except ValueError:date_invalid=True
check('V-error-fixture',date_invalid,'Fixture date is independently invalid.')
# Verify BFS snapshot sequence using an independent fixture runner, not Java implementation.
adj={n['id']:[] for n in fixture['trace']['nodes']}
for u,v in fixture['trace']['edges']:adj[u].append(v)
queue=['A'];seen={'A'};parents={n:'—' for n in adj};visited=set()
for i,expected in enumerate(fixture['trace']['frames']):
    current=queue.pop(0);states={n:'visited' if n in visited else 'active' if n==current else 'unvisited' for n in adj}
    check('V-A04',current==expected['current'] and queue==expected['queue'] and states==expected['states'] and parents==expected['parents'],f'BFS synthetic snapshot{i+1} matches independent runner.')
    for v in adj[current]:
        if v not in seen:seen.add(v);queue.append(v);parents[v]=current
    visited.add(current)
text_fit=load(o/'text-fit-validation.json')
check('V-Q-overflow',text_fit['ok'],{'checked_exported_text_and_cells':text_fit['checked'],'method':text_fit['method']})
ratios={name:{'black_text_on_fill':round(contrast('000000',t['fill']),2),'stroke_on_fill':round(contrast(t['stroke'],t['fill']),2),'stroke_on_white':round(contrast(t['stroke'],'FFFFFF'),2)} for name,t in policy['semantic'].items()}
check('D-C-textcontrast',all(x['black_text_on_fill']>=4.5 for x in ratios.values()),ratios)
text_diagnostic={'reference':'4.5:1 for normal text; diagnostic, not an additional palette approval','passed':True}
boundary_caution={k:v for k,v in ratios.items() if v['stroke_on_fill']<3}
receipt=load(Path(result['finalizerReceipt']))
check('E-finalizer',receipt.get('finalSha256')==sha(ppt),'Final file hash matches validated finalizer receipt.')
preflight=load(o/'preflight.json')
check('E-preflight',preflight.get('ok') is True,'Agent Slides preflight passes current schema/profile.')
validation={'ok':not failures,'scope':'Phase2 proof only; no full deck, no Phase3. Structural checks plus actual-font text measurements; separate visual review/application limits.','date':'2026-10-22','pptx':str(ppt),'pptx_sha256':sha(ppt),'checks_count':len(checks),'failures':failures,'checks':checks,'contrast':ratios,'contrast_boundary_diagnostic_below_3to1':boundary_caution,'contrast_policy':'Do not change approved palette. Boundary ratios below3 are review diagnostics; black text contrast and text labels support state recognition. No claim of universal accessibility compliance.','text_fit':{'checked':text_fit['checked'],'ok':text_fit['ok']},'native':{'nodes':len(node_records),'graph_edges':edge_count,'tables':table_count,'charts':chart_count,'rasterized_graphs':0},'stable_trace_coordinates':trace2==trace3,'unique_node_diameters_px':sorted(set(diameters)),'source_unchanged':not protected,'phase1_unchanged_except_profile':not modified,'preflight':{'ok':preflight.get('ok'),'issues':preflight.get('issues')},'powerpoint_application_validation':{'performed':False,'reason':'Microsoft PowerPoint not available in task environment; native edit/drag/save/reopen remains unverified.'},'rules_14pt_graph_trace_exceptions_used':[],'manual_review_required':['Final rendered Vietnamese/diacritics and visual density','PowerPoint edit/drag/save/reopen','Stroke boundary contrast on actual projector','Semantic correctness on future real data; proof uses synthetic fixture.']}
(o/'validation.json').write_text(json.dumps(validation,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({k:v for k,v in validation.items() if k in ['ok','checks_count','failures','native','stable_trace_coordinates','unique_node_diameters_px','contrast','contrast_boundary_diagnostic_below_3to1']},ensure_ascii=False,indent=2))
raise SystemExit(0 if validation['ok'] else 1)
