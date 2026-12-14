from pathlib import Path
import json,zipfile,copy,sys,xml.etree.ElementTree as E
root=Path(__file__).resolve().parent.parent;rev=sys.argv[1];stage=root/'.build'/rev
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
manifest=load(root/'technical-typography-manifest.json');data=load(stage/'changes.json')
N={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main','a14':'http://schemas.microsoft.com/office/drawing/2010/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math','mc':'http://schemas.openxmlformats.org/markup-compatibility/2006'}
for k,v in N.items():E.register_namespace(k,v)
q=lambda p:f'{{{N[p.split(":")[0]]}}}{p.split(":")[1]}'
name=lambda el:el.find('.//p:cNvPr',N).get('name')
by_slide={i:[x for x in data['changes'] if x['slide']==i] for i in range(1,16)}
with zipfile.ZipFile(manifest['sourcePptx']) as source,zipfile.ZipFile(stage/'authored.pptx') as authored:
 replacements={};wrapper_count=0
 for i,changes in by_slide.items():
  if not changes:continue
  part=f'ppt/slides/slide{i}.xml';tree=E.fromstring(source.read(part));spTree=tree.find('p:cSld/p:spTree',N)
  draft=E.fromstring(authored.read(part));edited={name(el):el for el in draft.find('p:cSld/p:spTree',N) if el.find('.//p:cNvPr',N) is not None}
  original={name(el):el for el in spTree if el.find('.//p:cNvPr',N) is not None}
  nextid=max(int(el.get('id')) for el in tree.findall('.//p:cNvPr',N))+1
  for c in changes:
   el=copy.deepcopy(edited[c['name']]);old=original.get(c['name'])
   nv=el.find('.//p:cNvPr',N)
   if old is not None:nv.set('id',old.find('.//p:cNvPr',N).get('id'))
   else:nv.set('id',str(nextid));nextid+=1
   maths=el.findall('.//a14:m',N)
   if maths:
    expected=[m for m in data['maths'] if m['slide']==i and m['name']==c['name']]
    # Table entries share an owner; preserve exactly the document-order formula text.
    if c['kind']=='table':expected=[m for m in data['maths'] if m['slide']==i and m['name']==c['name']]
    for omml,record in zip(maths,expected):
     if r'\mathcal{O}' in record['latex']:
      for run in omml.findall('.//m:r',N):
       if (run.find('m:t',N).text or '')=='O':
        pr=E.Element(q('m:rPr'));E.SubElement(pr,q('m:scr'),{q('m:val'):'script'});run.insert(0,pr)
    fallback=copy.deepcopy(el);fallback.find('.//p:cNvPr',N).set('id',str(nextid));nextid+=1
    k=0
    for para in fallback.findall('.//a:p',N):
     for m in list(para):
      if m.tag!=q('a14:m'):continue
      record=expected[k];txt=record['displayText'];k+=1
      if r'\mathcal{O}' in record['latex']:txt=txt.replace('O','𝒪')
      if r'\mathrm' not in record['latex']:
       txt=''.join(chr(0x1D434+ord(v)-65) if 'A'<=v<='Z' else ('ℎ' if v=='h' else chr(0x1D44E+ord(v)-97)) if 'a'<=v<='z' else v for v in txt)
      rp=m.find('.//a:rPr',N);r=E.Element(q('a:r'));pr=copy.deepcopy(rp) if rp is not None else E.Element(q('a:rPr'),{'sz':'1200'})
      for f in ['latin','ea','cs']:
       fEl=pr.find('a:'+f,N)
       if fEl is None:fEl=E.SubElement(pr,q('a:'+f))
       fEl.set('typeface','Cambria Math')
      r.append(pr);E.SubElement(r,q('a:t')).text=txt
      ix=list(para).index(m);para.remove(m);para.insert(ix,r)
    assert k==len(expected),(i,c['name'],k,len(expected))
    ac=E.Element(q('mc:AlternateContent'));ch=E.SubElement(ac,q('mc:Choice'),{'Requires':'a14'});ch.append(el);E.SubElement(ac,q('mc:Fallback')).append(fallback);el=ac;wrapper_count+=1
   if old is not None:
    ix=list(spTree).index(old);spTree.remove(old);spTree.insert(ix,el)
   else:spTree.append(el)
  for d in data['removeShapes']:
   if d['slide']==i and d['name'] in original and original[d['name']] in list(spTree):spTree.remove(original[d['name']])
  replacements[part]=E.tostring(tree,encoding='utf-8',xml_declaration=True)
  if i==12:
   np=f'ppt/notesSlides/notesSlide{i}.xml';note=E.fromstring(source.read(np));body=note.find('.//p:sp/p:txBody',N)
   if body is not None:
    p=E.SubElement(body,q('a:p'));r=E.SubElement(p,q('a:r'));E.SubElement(r,q('a:t')).text='Technical revision: ID-based illustrative pseudocode added, independently checked against FamilyTreeBuilder.java:35–47 initialization and parent/child grouping. The Java maps store edge objects; this teaching notation stores IDs. No query algorithm added.'
    replacements[np]=E.tostring(note,encoding='utf-8',xml_declaration=True)
 with zipfile.ZipFile(stage/'candidate.pptx','w',zipfile.ZIP_DEFLATED) as out:
  for inf in source.infolist():out.writestr(inf,replacements.get(inf.filename,source.read(inf.filename)))
(stage/'graft-receipt.json').write_text(json.dumps({'ok':True,'changedSlideParts':list(replacements),'nativeMathOwnerCompatibilityWrappers':wrapper_count,'unchanged':'All other package parts, master/layout/theme, native graph objects, original IDs and connector refs preserved from input','fallback':'editable DrawingML text/table; no raster; source native OMML in a14 Choice'},indent=2),encoding='utf-8')
print(json.dumps({'ok':True,'nativeMathOwners':wrapper_count,'changedParts':len(replacements)}))
