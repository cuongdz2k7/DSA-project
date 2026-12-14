from pathlib import Path
import json, zipfile, hashlib, collections
from lxml import etree as E
from pptx import Presentation

out=Path(__file__).resolve().parent
src=out.parents[1]/'docs/presentation/templates/Invoice Theme for SME by Slidesgo.pptx'
ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main','p':'http://schemas.openxmlformats.org/presentationml/2006/main'}
def save(name,data): (out/name).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
def walk(shapes):
    for s in shapes:
        yield s
        if s.shape_type==6: yield from walk(s.shapes)
def fonts(shapes):
    rows=[]
    for s in walk(shapes):
        if not s.has_text_frame: continue
        for p in s.text_frame.paragraphs:
            for r in p.runs:
                if r.text.strip(): rows.append({'shape':s.shape_id,'text':r.text,'font':r.font.name,'size_pt':r.font.size.pt if r.font.size else None,'bold':r.font.bold,'italic':r.font.italic,'level':p.level})
    return rows
p=Presentation(src)
with zipfile.ZipFile(src) as z:
    counts={k:collections.Counter() for k in ['fonts','sizes','colors','line_widths_pt','geometry','fills']}
    parts=[]
    for name in z.namelist():
        if not (name.startswith(('ppt/slides/slide','ppt/slideLayouts/slideLayout','ppt/slideMasters/slideMaster','ppt/theme/theme')) and name.endswith('.xml')):continue
        root=E.fromstring(z.read(name)); parts.append(name)
        for e in root.xpath('//a:latin',namespaces=ns): counts['fonts'][e.get('typeface')]+=1
        for e in root.xpath('//*[@sz]'): counts['sizes'][str(int(e.get('sz'))/100)]+=1
        for e in root.xpath('//a:srgbClr',namespaces=ns): counts['colors'][e.get('val')]+=1
        for e in root.xpath('//a:ln[@w]',namespaces=ns): counts['line_widths_pt'][str(round(int(e.get('w'))/12700,3))]+=1
        for e in root.xpath('//a:prstGeom',namespaces=ns): counts['geometry'][e.get('prst')]+=1
        for k in ['gradFill','pattFill','solidFill','blipFill','custGeom','effectLst']:
            counts['fills'][k]+=len(root.xpath('//a:'+k,namespaces=ns))
    themes={}
    for name in parts:
        if name.startswith('ppt/theme/'):
            root=E.fromstring(z.read(name)); themes[name]=E.tostring(root,pretty_print=True).decode()
    save('theme-xml.json',themes)
    base=Presentation(out/'base_template.pptx')
    with zipfile.ZipFile(out/'base_template.pptx') as bz:
        preserved={k: all(k in bz.namelist() and z.read(k)==bz.read(k) for k in parts if k.startswith(prefix)) for k,prefix in [('masters','ppt/slideMasters/'),('layouts','ppt/slideLayouts/'),('themes','ppt/theme/')]}
    save('package-validation.json',{'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'base_sha256':hashlib.sha256((out/'base_template.pptx').read_bytes()).hexdigest(),'source_zip_crc_error':z.testzip(),'base_slides':len(base.slides),'base_masters':len(base.slide_masters),'base_layouts':len(base.slide_layouts),'byte_identical_parts':preserved})
slides=[]
for i,s in enumerate(p.slides,1):
    ss=list(walk(s.shapes)); rr=fonts(s.shapes)
    slides.append({'slide':i,'layout':s.slide_layout.name,'master':s.slide_layout.slide_master.name,'title':s.shapes.title.text if s.shapes.title else None,'shape_counts':dict(collections.Counter(str(a.shape_type) for a in ss)),'tables':sum(a.has_table for a in ss),'charts':sum(a.has_chart for a in ss),'pictures':[{'shape_id':a.shape_id,'name':a.name,'bbox_in':[round(getattr(a,k)/914400,4) for k in ['left','top','width','height']]} for a in ss if a.shape_type==13],'runs':rr,'text_shapes':[{'id':a.shape_id,'name':a.name,'text':a.text,'bbox_in':[round(getattr(a,k)/914400,4) for k in ['left','top','width','height']],'placeholder':str(a.placeholder_format.type) if a.is_placeholder else None} for a in ss if a.has_text_frame]})
layouts=[]
for i,l in enumerate(p.slide_layouts):
    layouts.append({'index':i,'name':l.name,'master':l.slide_master.name,'shapes':len(l.shapes),'placeholders':[{'idx':a.placeholder_format.idx,'type':str(a.placeholder_format.type),'text':a.text if a.has_text_frame else None,'bbox_in':[round(getattr(a,k)/914400,4) for k in ['left','top','width','height']]} for a in l.placeholders],'runs':fonts(l.shapes)})
save('pptx-evidence.json',{'source':str(src),'slide_size_in':[p.slide_width/914400,p.slide_height/914400],'master_count':len(p.slide_masters),'layout_count':len(p.slide_layouts),'xml_counts':{k:v.most_common() for k,v in counts.items()},'layouts':layouts,'slides':slides})
r=json.loads((out/'resolved_manifest.json').read_text(encoding='utf-8'))
resolved={k:len(a['resolved_layouts']) for k,a in r['archetypes'].items() if a.get('resolved_layouts')}
unique={a['layout_index']:a for arch in r['archetypes'].values() for a in arch.get('resolved_layouts',[])}
save('comprehension-gate.json',{'palette':r['theme']['palette'],'resolved_archetypes':resolved,'resolved_archetype_count':len(resolved),'split_panels':[a for a in unique.values() if a.get('capabilities',{}).get('is_split_panel')],'color_zones_by_layout':{str(k):v.get('color_zones',[]) for k,v in unique.items()}})
print(json.dumps({'counts':{k:v.most_common(15) for k,v in counts.items()},'gate':resolved,'slides':[(s['slide'],s['layout'],s['title']) for s in slides]},ensure_ascii=False,indent=2))
