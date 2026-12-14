from pathlib import Path
import json,hashlib,datetime

proof=Path(__file__).resolve().parent
c=proof.parent;p=c.parent
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
def save(n,v):(proof/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
if not (proof/'baseline.json').exists():
    files=[]
    for f in c.rglob('*'):
        if not f.is_file() or proof in f.parents:continue
        files.append({'path':f.relative_to(p).as_posix(),'sha256':sha(f)})
        if f.suffix=='.json' and not any(x in f.parts for x in ['.tools','.uv-cache','.uv-tools']):json.loads(f.read_text(encoding='utf-8-sig'))
        elif f.suffix in {'.md','.txt','.log'} and not any(x in f.parts for x in ['.tools','.uv-cache','.uv-tools']):f.read_text(encoding='utf-8-sig')
    protected=[{'path':f.relative_to(p).as_posix(),'sha256':sha(f)} for d in ['templates','content','deck','output'] for f in (p/d).rglob('*') if f.is_file()]
    save('baseline.json',{'date':'2026-10-22','contracts_files':files,'protected_files':protected,'design_profile':json.loads((c/'design-profile.json').read_text(encoding='utf8'))})
semantic={
 'active':{'fill':'BFD3FF','stroke':'4F7EDC','label':'Đang xét'},
 'error':{'fill':'F4C1BF','stroke':'D46A63','label':'Lỗi'},
 'unvisited':{'fill':'F2D78C','stroke':'C89A2D','label':'Chưa thăm'},
 'visited':{'fill':'DADDE7','stroke':'8C93AA','label':'Đã thăm'},
 'result':{'fill':'C7DFC4','stroke':'6FA36A','label':'Kết quả'}}
policy={'version':'1.0','status':'approved user direction; proof under review','identity':'Technical Editorial Minimalism','base':{'background':'FFFFFF','text':'000000','muted_accent':'A1A8C0','soft_surface':'E1E5EE'},'semantic':semantic,'neutral_graph_stroke':'5F6980','typography':{'title':{'family':'Prata','pt':30},'body':{'family':'Roboto','pt':12},'graph':{'family':'Roboto','pt':12},'trace':{'family':'Roboto','pt':12},'pseudocode':{'family':'Consolas','pt':14}},'approved_graph_trace_exceptions':[],'sizing':{'method':'measured text padded rectangle circumscribed by circle','font_measurement':'actual installed/embedded font via skia-canvas','padding_px':8,'rounding_safety_px':2,'label_policy':'Use a stable short ID when required circle exceeds allocated label budget; preserve full name in key/notes; never shrink font'},'implementation_units':{'px_per_in':96,'px_per_pt':96/72},'proof_scope':{'slides':4,'synthetic_data':True,'animations':'static proof frames only; no project-wide animation policy inferred'},'machine_checks':['semantic_pair','graph_circle','graph_trace_12pt','pseudocode_14pt','safe_circle_text_corners','stable_node_coordinates','attached_connector_identity','fixture_edges','native_table_chart','no_graph_effects','no_autofit_shrink','source_hash','profile_schema'],'manual_checks':['Vietnamese appearance in final render','perceptual density and hierarchy','connector readability','PowerPoint edit/drag/save/reopen','semantic meaning on future actual data','14pt exception rationale approval']}
save('design-system-policy.json',policy)
schema=json.loads((c/'design-profile-schema.json').read_text(encoding='utf8'))['schema']
profile=json.loads((c/'design-profile.json').read_text(encoding='utf8'))
profile.update(primary_color_hex='000000',allowed_fonts=['Prata','Roboto','Consolas'],allowed_colors_hex=list(dict.fromkeys(list(policy['base'].values())+[v for s in semantic.values() for k,v in s.items() if k in ['fill','stroke']]+['5F6980'])),default_font_size_pt=12,min_font_size_pt=12,max_font_size_pt=80)
assert not set(profile)-set(schema['properties'])
(c/'design-profile.json').write_text(json.dumps(profile,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
save('profile-change.json',{'basis':'User Phase 2 approval, 2026-10-22','before':json.loads((proof/'baseline.json').read_text(encoding='utf8'))['design_profile'],'after':profile,'notes':['Primary black is an explicit safe default for new text, not a mutation of template theme accent1.','Semantic role mapping and font-role checks live in design-system-policy.json; no custom fields added to Agent Slides profile.','Min font 12 applies newly authored proof content. Phase 1 source objects remain unmodified.','No graph/trace 14pt exception is authorized in the proof.','No global no-effects switch: source inherited decorative pictures are preserved; graph/chart effects are checked by object role.']})
print(json.dumps({'profile_keys':len(profile),'palette_colors':len(profile['allowed_colors_hex']),'status':'prepared'},ensure_ascii=False))
