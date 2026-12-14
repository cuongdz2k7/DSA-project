from pathlib import Path
import json,re,hashlib,zipfile
root=Path(__file__).resolve().parent.parent;project=root.parents[2]
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
results=[]
def check(name,passed,detail=''):results.append(dict(check=name,passed=bool(passed),detail=detail))
old=(root/'.build/sources/CONTENT_RULES.before.md').read_text(encoding='utf-8-sig');new=(project/'rules/CONTENT_RULES.md').read_text(encoding='utf-8-sig')
for i in range(1,9):
 key=f'| C{i:02} |';check(f'C{i:02}-verbatim',next(s for s in old.splitlines() if s.startswith(key))==next(s for s in new.splitlines() if s.startswith(key)))
check('C09-verbatim',old.split('> Mỗi mạch lập luận')[1].split('\n')[0]==new.split('> Mỗi mạch lập luận')[1].split('\n')[0])
c10='Với slide thiên về lý thuyết, Codex phải thiết kế thứ tự tiếp nhận kiến thức trước khi thiết kế layout. Mỗi slide cần xác định thông điệp chính, kiến thức cốt lõi, lập luận giải thích và kết luận hoặc cầu nối cần thiết. Các thành phần này được tổ chức linh hoạt theo nhiệm vụ nhận thức, không ép thành bốn khối cố định. Định nghĩa không được thay thế cho giải thích; công thức không được thay thế cho lập luận; một ví dụ không được coi là chứng minh tổng quát.'
check('C10-verbatim',c10 in new)
for rel in ['AGENTS.md','WORKFLOW.md','content/CONTENT_PLAN.md']:
 text=(project/rel).read_text(encoding='utf-8-sig');check(rel+'-C10','C10' in text);check(rel+'-workflow','Global Narrative Strategy → Section Content Plan → Visual Storyboard → Content–Visual Architecture → Slide Specs → Build → Render → QA' in text)
for rel in ['AGENTS.md','README.md','content/CONTENT_PLAN.md','content/SLIDE_SPECS.md','output/README.md']:
 check(rel+'-G6','G6' in (project/rel).read_text(encoding='utf-8-sig'))
docs=[project/r for r in ['AGENTS.md','WORKFLOW.md','README.md','rules/CONTENT_RULES.md','rules/VISUAL_RULES.md','content/GLOBAL_NARRATIVE_STRATEGY.md','content/CONTENT_PLAN.md','content/SLIDE_SPECS.md','output/README.md']]
docs+=list((project/'content/sections/family-graph-modeling').glob('*.md'))+[root/'README.md',root/'qa-report.md',root/'slide-list.md']
broken=[]
for p in docs:
 for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8-sig')):
  target=link.split('#')[0].strip('<>')
  if not target or target.startswith(('https:','http:','mailto:')):continue
  if not (p.parent/target).exists():broken.append({'doc':str(p.relative_to(project)),'target':target})
check('local-links',not broken,broken)
baseline=load(root/'.build/baseline.json');changed=[p for p,h in baseline.items() if not (project/p).exists() or sha(project/p)!=h]
check('all-protected-files',not changed,{'count':len(baseline),'changed':changed})
check('final-file-matches-finalizer',sha(root/'presentation.pptx')==load(root/'finalizer-validation.json')['finalSha256'])
check('render-count',len(list((root/'renders').glob('*.png')))==15)
check('no-whole-deck',not(project/'output/presentation.pptx').exists())
check('pre-coverage',load(root/'content-coverage.prebuild.json')['status']=='PASS')
check('post-coverage',load(root/'content-coverage.postbuild.json')['status']=='PASS')
check('specs-canonical',sha(root/'specs.json')==sha(project/'content/sections/family-graph-modeling/SLIDE_SPECS.json'))
check('roles', {r:sum(s['slide_type']==r for s in load(root/'specs.json')['slides']) for r in ['CONTENT','HYBRID','VISUALIZATION']}=={'CONTENT':6,'HYBRID':8,'VISUALIZATION':1})
failed=[x for x in results if not x['passed']]
result={'ok':not failed,'checks':len(results),'failures':failed,'details':results}
(root/'delivery-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='details'},ensure_ascii=False))
raise SystemExit(0 if not failed else 1)
