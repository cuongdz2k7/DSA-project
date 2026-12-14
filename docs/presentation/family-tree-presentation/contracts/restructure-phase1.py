"""One-time, lossless relocation of the Phase 1 presentation project."""
from pathlib import Path
import hashlib,json,shutil,re

parent=Path(__file__).resolve().parent
repo=parent.parents[1]
old=parent/'output/family-tree'
original=parent/'templates/Invoice Theme for SME by Slidesgo.pptx'
project=parent/'family-tree-presentation'
contracts=project/'contracts'
for path in [old,original,project,contracts]:
    assert path.resolve().is_relative_to(repo.resolve()),path
assert old.is_dir() and original.is_file()
assert not project.exists(),'Destination exists; do not overwrite.'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
before=[{'old_path':str(f.relative_to(repo)).replace('\\','/'),'relative':str(f.relative_to(old)).replace('\\','/'),'sha256':sha(f),'bytes':f.stat().st_size} for f in old.rglob('*') if f.is_file()]
template_hash=sha(original)
project.mkdir()
shutil.move(str(old),str(contracts))
(project/'templates').mkdir()
shutil.move(str(original),str(project/'templates/template.pptx'))
for n in ['rules','content','deck','output']:(project/n).mkdir()

# Preserve exact originals of every first-party textual artifact before updating paths.
history=contracts/'history/pre-restructure'
history.mkdir(parents=True)
for f in contracts.iterdir():
    if f.is_file() and f.suffix in {'.json','.md','.py','.mjs','.txt','.log'}:
        shutil.copy2(f,history/f.name)

root_repo='docs/presentation/family-tree-presentation'
new_contracts=root_repo+'/contracts'
new_template=root_repo+'/templates/template.pptx'
old_abs='C:/Users/Cuong/Desktop/DSA/DSA-project/output/family-tree'
old_docs_abs='C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/output/family-tree'
new_abs=str(contracts).replace('\\','/')

def update_string(s):
    # Handle real strings after JSON decoding, including both slash styles.
    for a,b in [(old_docs_abs,new_abs),(old_abs,new_abs),
                ('C:/Users/Cuong/Desktop/DSA/DSA-project/docs/presentation/templates/Invoice Theme for SME by Slidesgo.pptx',str(project/'templates/template.pptx').replace('\\','/')),
                ('docs/presentation/templates/Invoice Theme for SME by Slidesgo.pptx',new_template),
                ('docs/presentation/output/family-tree',new_contracts),('output/family-tree',new_contracts)]:
        s=s.replace(a,b).replace(a.replace('/','\\'),b.replace('/','\\'))
    return s

def recurse(v):
    if isinstance(v,str):return update_string(v)
    if isinstance(v,list):return [recurse(x) for x in v]
    if isinstance(v,dict):return {k:recurse(x) for k,x in v.items()}
    return v

changed=[]
for f in list(contracts.iterdir()):
    if not f.is_file():continue
    if f.suffix=='.json':
        d=json.loads(f.read_text(encoding='utf-8-sig'));new=recurse(d)
        if new!=d:
            f.write_text(json.dumps(new,ensure_ascii=False,indent=2)+'\n',encoding='utf8');changed.append(f.name)
    elif f.suffix in {'.md','.py','.mjs','.txt','.log'}:
        s=f.read_text(encoding='utf-8-sig');n=update_string(s)
        n=n.replace("out.parents[1]/'"+new_template+"'","out.parent/'templates/template.pptx'")
        n=n.replace("o.parents[1]/'"+new_template+"'","o.parent/'templates/template.pptx'")
        n=n.replace('`../../'+new_template+'`','`../templates/template.pptx`')
        if f.suffix=='.mjs':
            n=n.replace("import fs from 'node:fs/promises';","import fs from 'node:fs/promises';\nimport { fileURLToPath } from 'node:url';")
            n=n.replace("await FileBlob.load('"+str(project/'templates/template.pptx').replace('\\','/')+"')","await FileBlob.load(fileURLToPath(new URL('../templates/template.pptx', root)))")
        if n!=s:f.write_text(n,encoding='utf8');changed.append(f.name)

# Phase 1 design findings remain analysis, not an approved Phase 2 ruleset.
for name in ['design-system.md','layout-proposals.md','layout-catalog.md','visual-analysis.md']:
    f=contracts/name;s=f.read_text(encoding='utf8')
    banner='> **Phạm vi Phase 1:** tài liệu phân tích/đề xuất được bảo toàn; không phải ruleset chính thức. Phase 2 chưa thực hiện, chưa có quy tắc nào được phê duyệt bằng việc di chuyển file.\n\n'
    f.write_text(banner+s,encoding='utf8')
    if name not in changed:changed.append(name)

f=contracts/'phase1-report.md';s=f.read_text(encoding='utf8')
s=s.replace('Dùng đúng file được chỉ định, không rename/sửa file nguồn.','Nội dung nhị phân nguồn giữ nguyên; file đã được đổi tên thành `template.pptx` khi tái cấu trúc ngày 22/10/2026 theo yêu cầu người dùng.')
s=s.replace('chưa có quy tắc nào','chưa có quy tắc nào')
f.write_text('> **Cập nhật tổ chức 22/10/2026:** Phase 1 chỉ phụ trách phân tích template và contracts. Design System/layout proposals bên dưới là kết quả phân tích chưa phê duyệt; ruleset chính thức thuộc Phase 2. Bản báo cáo trước cập nhật được giữ nguyên byte tại `history/pre-restructure/phase1-report.md`.\n\n'+s,encoding='utf8')

entries=[]
for row in before:
    target=contracts/row['relative'];actual=sha(target)
    backup=history/row['relative']
    assert actual==row['sha256'] or (backup.is_file() and sha(backup)==row['sha256']),row
    entries.append({**row,'new_path':str(target.relative_to(repo)).replace('\\','/'),'sha256_after':actual,'unchanged_bytes':actual==row['sha256'],'original_backup':str(backup.relative_to(project)).replace('\\','/') if actual!=row['sha256'] else None})
assert sha(project/'templates/template.pptx')==template_hash
result={'date':'2026-10-22','project_root':str(project),'source_file_count':len(before),'all_original_bytes_preserved':True,'template':{'old_path':str(original),'new_path':str(project/'templates/template.pptx'),'sha256':template_hash},'changed_text_files':changed,'historical_reference_policy':'history/pre-restructure and extraction-raw/extraction-upstream are immutable historical evidence; their original paths are provenance, not active references. Third-party runtime cache is opaque and retained byte-for-byte; use run-slides.ps1 instead of relocated executable launchers.','files':entries}
(contracts/'migration-manifest.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({k:v for k,v in result.items() if k!='files'},ensure_ascii=False,indent=2))
shutil.move(str(Path(__file__)),str(contracts/'restructure-phase1.py'))
