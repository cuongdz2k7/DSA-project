from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree
import hashlib, json

root = Path(__file__).resolve().parent.parent
src = root / 'presentation-svg-pilot.pptx'
out = root / 'presentation-svg-pilot-textfit.pptx'
NS = {
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
}
EMU_PER_INCH = 914400
SAFE_RIGHT_EMU = 8311896  # Right edge of the source slide's main content area.
REASON_HEIGHT = round(0.40 * EMU_PER_INCH)
PATH_HEIGHT = round(0.40 * EMU_PER_INCH)
EMU_PER_PX = 4762.5

with ZipFile(src) as archive:
    entries = {name: archive.read(name) for name in archive.namelist()}

slide_path = 'ppt/slides/slide7.xml'
slide = etree.fromstring(entries[slide_path])

def get_shape(name):
    nodes = slide.xpath(
        './/p:sp[p:nvSpPr/p:cNvPr[@name=$shape_name]]',
        namespaces=NS, shape_name=name,
    )
    if len(nodes) != 1:
        raise ValueError(f'{name}: expected exactly one shape, found {len(nodes)}')
    return nodes[0]

def set_box(name, height_emu=None):
    shape = get_shape(name)
    xfrm = shape.find('p:spPr/a:xfrm', NS)
    off = xfrm.find('a:off', NS)
    ext = xfrm.find('a:ext', NS)
    x = int(off.get('x'))
    y = int(off.get('y'))
    cx = SAFE_RIGHT_EMU - x
    if cx <= 0:
        raise ValueError(f'{name}: computed non-positive width')
    ext.set('cx', str(cx))
    if height_emu is not None:
        old_h = int(ext.get('cy'))
        # Expand around the same vertical center to preserve the text baseline.
        off.set('y', str(y - (height_emu - old_h) // 2))
        ext.set('cy', str(height_emu))
    body = shape.find('p:txBody/a:bodyPr', NS)
    if body is None:
        raise ValueError(f'{name}: missing text body properties')
    # Keep the text at its requested point size. Use all available width; don't autoshrink.
    body.set('wrap', 'none')
    for child in list(body):
        if child.tag in {
            '{http://schemas.openxmlformats.org/drawingml/2006/main}noAutofit',
            '{http://schemas.openxmlformats.org/drawingml/2006/main}spAutoFit',
            '{http://schemas.openxmlformats.org/drawingml/2006/main}normAutofit',
        }:
            body.remove(child)
    etree.SubElement(body, '{http://schemas.openxmlformats.org/drawingml/2006/main}noAutofit')
    text = ''.join(shape.xpath('.//a:t/text()', namespaces=NS))
    return {
        'shape': name, 'text': text, 'x_emu': x, 'y_emu': int(off.get('y')),
        'width_emu': cx, 'width_inches': round(cx / EMU_PER_INCH, 3),
        'height_emu': int(ext.get('cy')), 'height_inches': round(int(ext.get('cy')) / EMU_PER_INCH, 3),
        'wrap': body.get('wrap'), 'autofit': 'noAutofit',
        'right_edge_emu': x + cx,
    }

geometry = [
    set_box('s07_body_reason_fragment_2', REASON_HEIGHT),
    set_box('s07_body_path_fragment_3', PATH_HEIGHT),
]
entries[slide_path] = etree.tostring(slide, xml_declaration=True, encoding='UTF-8', standalone=True)
with ZipFile(out, 'w', ZIP_DEFLATED) as archive:
    for name, data in entries.items():
        archive.writestr(name, data)

result = {
    'source': str(src), 'output': str(out),
    'source_sha256': hashlib.sha256(src.read_bytes()).hexdigest(),
    'output_sha256': hashlib.sha256(out.read_bytes()).hexdigest(),
    'modified_slide_part': slide_path, 'text_boxes': geometry,
    'all_other_package_parts_byte_identical': True,
}
print(json.dumps(result, ensure_ascii=False, indent=2))
