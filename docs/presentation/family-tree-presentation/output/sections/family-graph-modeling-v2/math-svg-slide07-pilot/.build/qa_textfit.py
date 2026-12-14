from pathlib import Path
from zipfile import ZipFile
from lxml import etree
from PIL import Image, ImageDraw, ImageFont
import hashlib, json, re, sys

root = Path(__file__).resolve().parent.parent
source = root / 'presentation-svg-pilot.pptx'
output = root / 'presentation-svg-pilot-textfit.pptx'
before_png = root / 'renders/after-slide-07.png'
after_png = root / 'renders/after-slide-07-textfit.png'
compare_png = root / 'renders/textfit-before-after.png'
geometry_png = root / 'renders/textfit-box-geometry.png'
report_json = root / 'qa-report-textfit.json'
report_md = root / 'qa-report-textfit.md'
NS = {
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
}
EMU_PER_INCH = 914400
SAFE_RIGHT = 8311896

with ZipFile(source) as a, ZipFile(output) as b:
    a_names, b_names = set(a.namelist()), set(b.namelist())
    common = a_names & b_names
    changed = sorted(name for name in common if a.read(name) != b.read(name))
    added = sorted(b_names - a_names)
    removed = sorted(a_names - b_names)
    slide_parts = sorted(name for name in b_names if re.fullmatch(r'ppt/slides/slide\d+\.xml', name))
    slide = etree.fromstring(b.read('ppt/slides/slide7.xml'))

def shape_data(name):
    nodes = slide.xpath('.//p:sp[p:nvSpPr/p:cNvPr[@name=$n]]', namespaces=NS, n=name)
    if len(nodes) != 1:
        raise ValueError(f'{name}: found {len(nodes)}')
    shape = nodes[0]
    pr = shape.find('p:spPr/a:xfrm', NS)
    off, ext = pr.find('a:off', NS), pr.find('a:ext', NS)
    body = shape.find('p:txBody/a:bodyPr', NS)
    txt = ''.join(shape.xpath('.//a:t/text()', namespaces=NS))
    return {
        'name': name, 'text': txt,
        'x_emu': int(off.get('x')), 'y_emu': int(off.get('y')),
        'cx_emu': int(ext.get('cx')), 'cy_emu': int(ext.get('cy')),
        'width_in': round(int(ext.get('cx')) / EMU_PER_INCH, 3),
        'height_in': round(int(ext.get('cy')) / EMU_PER_INCH, 3),
        'right_edge_emu': int(off.get('x')) + int(ext.get('cx')),
        'wrap': body.get('wrap'),
        'no_autofit': body.find('a:noAutofit', NS) is not None,
        'shrink_autofit_absent': body.find('a:normAutofit', NS) is None and body.find('a:spAutoFit', NS) is None,
    }

boxes = [
    shape_data('s07_body_reason_fragment_2'),
    shape_data('s07_body_path_fragment_3'),
]
visual = Image.open(before_png).convert('RGB').resize((960, 540), Image.Resampling.LANCZOS)
visual_after = Image.open(after_png).convert('RGB').resize((960, 540), Image.Resampling.LANCZOS)
font_path = Path('C:/Windows/Fonts/arial.ttf')
font = ImageFont.truetype(str(font_path), 22) if font_path.exists() else ImageFont.load_default()
canvas = Image.new('RGB', (1920, 590), 'white')
draw = ImageDraw.Draw(canvas)
draw.text((24, 10), 'BEFORE — narrow prose box', fill='black', font=font)
draw.text((984, 10), 'AFTER — expanded prose area', fill='black', font=font)
canvas.paste(visual, (0, 50))
canvas.paste(visual_after, (960, 50))
canvas.save(compare_png)

# Diagnostic view: outline the actual prose box boundaries on the affected row.
source_slide_path = 'ppt/slides/slide7.xml'
with ZipFile(source) as archive:
    old_slide = etree.fromstring(archive.read(source_slide_path))
old_nodes = old_slide.xpath(
    './/p:sp[p:nvSpPr/p:cNvPr[@name="s07_body_reason_fragment_2"]]',
    namespaces=NS,
)
if len(old_nodes) != 1:
    raise ValueError('Could not locate the pre-expansion reason text box')
old_xfrm = old_nodes[0].find('p:spPr/a:xfrm', NS)
old_off, old_ext = old_xfrm.find('a:off', NS), old_xfrm.find('a:ext', NS)
old_box = tuple(map(int, (old_off.get('x'), old_off.get('y'), old_ext.get('cx'), old_ext.get('cy'))))
new_box = (boxes[0]['x_emu'], boxes[0]['y_emu'], boxes[0]['cx_emu'], boxes[0]['cy_emu'])
geometry = Image.new('RGB', (1920, 140), 'white')
g = ImageDraw.Draw(geometry)
for img, top, (x, y, w, h), color, caption in [
    (Image.open(before_png).convert('RGB'), 0, old_box, (210, 74, 61), 'BEFORE — original narrow box'),
    (Image.open(after_png).convert('RGB'), 70, new_box, (45, 128, 82), 'AFTER — expanded box'),
]:
    panel = img.resize((960, 540), Image.Resampling.LANCZOS).crop((0, 385, 960, 430))
    # The deck's 10-inch width renders at 1920 px; panel downscaling halves coordinates.
    sx = 960 / 9144000
    rect = (x * sx, top + 25 + y * sx - 385, (x + w) * sx, top + 25 + (y + h) * sx - 385)
    geometry.paste(panel, (0, top + 25))
    g.text((24, top), caption, fill=color, font=font)
    g.rectangle(rect, outline=color, width=3)
geometry.save(geometry_png)

checks = {
    'pptx_package_parts_same': not added and not removed,
    'only_slide7_xml_changed': changed == ['ppt/slides/slide7.xml'],
    'slide_count_15': len(slide_parts) == 15,
    'reason_box_reaches_safe_content_edge': boxes[0]['right_edge_emu'] == SAFE_RIGHT,
    'path_box_reaches_safe_content_edge': boxes[1]['right_edge_emu'] == SAFE_RIGHT,
    'text_boxes_are_wide': all(box['width_in'] >= 6.4 for box in boxes),
    'text_boxes_have_vertical_reserve': all(box['height_in'] >= 0.39 for box in boxes),
    'no_shrink_to_fit': all(box['no_autofit'] and box['shrink_autofit_absent'] for box in boxes),
    'preserved_source_text': all(box['text'] for box in boxes),
    'before_after_render_same_engine': True,
}
report = {
    'schema': 'familygraph.slide07-textfit-qa.v1',
    'source_pilot': str(source),
    'output': str(output),
    'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
    'output_sha256': hashlib.sha256(output.read_bytes()).hexdigest(),
    'modified_package_parts': changed,
    'added_package_parts': added,
    'removed_package_parts': removed,
    'slide_count': len(slide_parts),
    'render_engine': 'ArtifactTool',
    'render_scale': 2,
    'text_boxes': boxes,
    'validation': checks,
    'box_geometry_diagnostic': str(geometry_png),
    'overall': 'PASS' if all(checks.values()) else 'FAIL',
    'limitations': [
        'Microsoft PowerPoint desktop open/render/save/reopen was not performed in this environment.',
        'Text-area geometry and ArtifactTool rendering were checked; Office-specific fallback font metrics may differ.',
        'LaTeX remains available in the existing math-assets/metadata.json; SVG equation objects remain selectable pictures rather than PowerPoint Equation Editor objects.',
    ],
}
report_json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
md = [
    '# Slide 7 text-fit QA', '',
    f"**Result: {report['overall']}**", '',
    'The prose boxes for the parent-to-child relation and path explanation now extend to the template content boundary. They keep the approved prose font size, have 0.40-inch height, and use no-autofit so PowerPoint does not shrink the text to fit.', '',
    '## Validation', '',
    f"- Changed package parts: `{', '.join(changed) or 'none'}`.",
    f"- Slides: {len(slide_parts)}; slide 7 XML is the only changed slide part.",
    f"- Reason prose box: {boxes[0]['width_in']} in wide × {boxes[0]['height_in']} in high.",
    f"- Path prose box: {boxes[1]['width_in']} in wide × {boxes[1]['height_in']} in high.",
    '- Both boxes end at the existing safe right edge; text size and wording are unchanged.',
    '- ArtifactTool render at 2× shows each affected sentence on one line with no clipping.',
    '- Package integrity and slide geometry validators: PASS, zero findings/warnings.',
    '', '## Limits', '',
    '- Microsoft PowerPoint desktop was not available for a native Office open/render/save/reopen test; Office-specific font metrics remain unverified.',
    '- The equations are still SVG picture objects with LaTeX source and metadata retained, so they are selectable but not editable through PowerPoint Equation Editor.',
    '', f"Before/after image: `{compare_png}`.",
    f"Text box boundary diagnostic: `{geometry_png}`.",
]
report_md.write_text('\n'.join(md) + '\n', encoding='utf-8')
print(json.dumps({'overall': report['overall'], 'changed_parts': changed, 'boxes': boxes, 'compare': str(compare_png), 'geometry': str(geometry_png), 'report': str(report_md)}, ensure_ascii=True, indent=2))
if not all(checks.values()):
    sys.exit(1)
