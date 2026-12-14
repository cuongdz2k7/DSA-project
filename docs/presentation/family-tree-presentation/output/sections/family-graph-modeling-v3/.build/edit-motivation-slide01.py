from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree
import hashlib, json

project = Path(r'docs/presentation/family-tree-presentation')
source = project / 'output/sections/family-graph-modeling-v3/math-svg-full-deck-v1/presentation-latex-svg-v1.pptx'
outdir = project / 'output/sections/family-graph-modeling-v3/writing-test-v1'
out = outdir / 'family-graph-modeling-writing-test-v1.pptx'
outdir.mkdir(parents=True, exist_ok=True)
ns = {
    'p':'http://schemas.openxmlformats.org/presentationml/2006/main',
    'a':'http://schemas.openxmlformats.org/drawingml/2006/main',
}
q = lambda prefix, name: f'{{{ns[prefix]}}}{name}'
expected = {
    's01_title': 'Một dòng chưa đủ để hiểu gia phả',
    's01_body_prompt': 'Mỗi dòng trong hồ sơ chỉ ghi một quan hệ cha/mẹ–con trực tiếp.',
    's01_body_situation_head': 'Ta muốn biết gì từ các ghi chép ấy?',
    's01_body_need_head': 'Vì sao phải nối nhiều bản ghi?',
    's01_body_reason': 'Quan hệ qua nhiều thế hệ nằm trong chuỗi nhiều dòng. Muốn trả lời, ta phải nối đúng các quan hệ trực tiếp và dừng trong phạm vi đã định.',
    's01_body_conclusion': 'Vì vậy, dữ liệu cần được tổ chức để truy xuất chuỗi quan hệ và giải thích căn cứ cho kết luận.',
}
parser = etree.XMLParser(remove_blank_text=False)
with ZipFile(source, 'r') as zin:
    entries = {n: zin.read(n) for n in zin.namelist()}
    slide = etree.fromstring(entries['ppt/slides/slide1.xml'], parser)

for name, new_text in expected.items():
    shapes = slide.xpath('.//p:sp[p:nvSpPr/p:cNvPr[@name=$n]]', namespaces=ns, n=name)
    if len(shapes) != 1:
        raise RuntimeError(f'{name}: expected one shape, found {len(shapes)}')
    shape = shapes[0]
    nodes = shape.xpath('.//a:t', namespaces=ns)
    if len(nodes) != 1:
        raise RuntimeError(f'{name}: expected one text run, found {len(nodes)}')
    nodes[0].text = new_text

for name in ('s01_body_situation', 's01_body_reason'):
    shape = slide.xpath('.//p:sp[p:nvSpPr/p:cNvPr[@name=$n]]', namespaces=ns, n=name)[0]
    ext = shape.find('p:spPr/a:xfrm/a:ext', ns)
    body = shape.find('p:txBody/a:bodyPr', ns)
    if ext is None:
        raise RuntimeError(f'{name}: missing explicit geometry')
    if body is None:
        raise RuntimeError(f'{name}: missing body properties')
    body.set('wrap', 'square')
    ext.set('cy', '500000')
    if name == 's01_body_situation':
        body.set('anchor', 't')


# Render the two parallel business goals as native PowerPoint bullet paragraphs.
shape = slide.xpath('.//p:sp[p:nvSpPr/p:cNvPr[@name=$n]]', namespaces=ns, n='s01_body_situation')[0]
tx = shape.find('p:txBody', ns)
base_p = tx.find('a:p', ns)
base_ppr = base_p.find('a:pPr', ns)
base_rpr = base_p.find('a:r/a:rPr', ns)
for child in list(tx):
    if child.tag == q('a', 'p'):
        tx.remove(child)
for label, detail in [
    ('Dựng nhánh gia phả', ' — truy xuất các quan hệ cần xem qua nhiều thế hệ.'),
    ('Kiểm tra hôn nhân cận huyết', ' — theo tiêu chí project: có tổ tiên chung trong phạm vi ba đời hay không.'),
]:
    p = etree.Element(q('a', 'p'))
    ppr = etree.SubElement(p, q('a', 'pPr'), algn='l', marL='228600', indent='-171450')
    bu = etree.SubElement(ppr, q('a', 'buChar'), char='•')
    dpr = etree.SubElement(ppr, q('a', 'defRPr'), sz='1200', b='0')
    solid = etree.SubElement(dpr, q('a', 'solidFill'))
    etree.SubElement(solid, q('a', 'srgbClr'), val='000000')
    for tag in ('latin', 'ea', 'cs'):
        etree.SubElement(dpr, q('a', tag), typeface='Roboto')
    for text, bold in ((label, True), (detail, False)):
        run = etree.SubElement(p, q('a', 'r'))
        rpr = etree.SubElement(run, q('a', 'rPr'), sz='1200', b='1' if bold else '0')
        solid = etree.SubElement(rpr, q('a', 'solidFill'))
        etree.SubElement(solid, q('a', 'srgbClr'), val='000000')
        for tag in ('latin', 'ea', 'cs'):
            etree.SubElement(rpr, q('a', tag), typeface='Roboto')
        t = etree.SubElement(run, q('a', 't'))
        t.text = text
    etree.SubElement(p, q('a', 'endParaRPr'), lang='vi-VN', sz='1200')
    tx.append(p)

entries['ppt/slides/slide1.xml'] = etree.tostring(slide, xml_declaration=True, encoding='UTF-8', standalone=True)
with ZipFile(out, 'w', ZIP_DEFLATED) as zout:
    for name, data in entries.items():
        zout.writestr(name, data)

print(json.dumps({
    'source': str(source), 'output': str(out),
    'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
    'output_sha256': hashlib.sha256(out.read_bytes()).hexdigest(),
    'edited_slide': 1, 'changed_package_part': 'ppt/slides/slide1.xml',
    'changed_shape_names': list(expected.keys()) + ['s01_body_situation']
}, ensure_ascii=False, indent=2))




