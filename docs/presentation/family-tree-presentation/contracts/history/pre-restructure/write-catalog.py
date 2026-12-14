from pathlib import Path
import json
o=Path(__file__).resolve().parent
d=json.loads((o/'pptx-evidence.json').read_text(encoding='utf8'))
m=json.loads((o/'all-masters-inventory.json').read_text(encoding='utf8'))
intro='''# Layout Catalog & Gap Analysis

## Cách đọc catalog

**[E]** Nguồn có 52 slide, 2 master, 33 physical layouts: 31 layout trên master nội dung và 2 trên master tài nguyên. CLI chỉ catalog 31 layout của master đầu. Hai master có cùng tên hiển thị `simple-light-2`; phải phân biệt bằng part path, không dùng tên để nhận diện.

- Master nội dung `/ppt/slideMasters/slideMaster1.xml` → theme3; slide 1–34.
- Master tài nguyên `/ppt/slideMasters/slideMaster2.xml` → theme1; slide 35–52. Không chọn palette này cho bài chính.
- Layout index bên dưới là **0-based trong master nội dung**; sample slide là **1-based**.
- Đơn vị geometry: inch; `(x,y,w,h)`. Placeholder geometry là [E]; đánh giá phù hợp là [I].

Các pattern timeline/hierarchy/table trên slide thường không tự nằm trong layout. `base_template.pptx` zero-slide giữ các masters/layouts, không giữ các ví dụ đó thành slide để dùng trực tiếp.

## Phù hợp với nhu cầu bài thuật toán / gia phả

| Nhu cầu | Có sẵn | Mức độ / giới hạn | Hướng dùng |
|---|---|---|---|
| Title / section divider | layout 0; 1/25; slide 1/5/25 | Tốt; cover title 70 pt, section 50 pt, số 80 pt; layout 25 có ảnh bên trái | Giữ bố cục/placeholder |
| Motivation / problem statement | layout 7, 15, 18; slide 4/7/6 | Tốt cho ý ngắn; body gốc 12 pt | Chọn một luận điểm hoặc hai cột, không nhồi bài toán dài |
| Technical explanation | layout 15/17/18/20; slide 7/8/6/9 | Khá; các cột rộng ít, không có vùng graph trạng thái | Đề xuất P2 khi có graph; tăng body cần duyệt |
| Data input / query definitions | hai cột 18, table slide 22/28 | Một phần; table nằm trên slide, chưa có contract layout chuyên biệt | P4 |
| Family-tree diagram | hierarchy slide 21 trên layout 4 | Một phần; native shapes/connectors nhưng cây nhiều đường chưa có | P1 |
| Algorithm visualization | timeline slide 20/26, hierarchy 21 | Một phần; không có queue/stack/visited đi kèm | P2 |
| Step-by-step trace | timeline 20/26, table 22/28 | Thiếu layout đồng bộ bước/biến/invariant | P3 |
| Comparison / summary | layout 17/18/21; table 22/28; slide 8/10 | Tốt cho so sánh đơn giản; chưa định nghĩa technical criteria | P5 |

Các đề xuất P1–P5 được đặc tả trong [layout-proposals.md](layout-proposals.md); chưa tạo master layout hoặc slide minh họa mới.

## Những binding tự động cần thận trọng

Manifest có 15 archetype được resolve, mỗi archetype gắn 31 layout. Điều này **không chứng minh 31 layout đều phù hợp**. Ví dụ `bar_chart` ưu tiên layout 2 và 29 vì có body placeholder; thực tế body chỉ `(0.7874,1.3296,8.4252,0.4400)`, quá thấp để chứa chart kỹ thuật. Các layout khác có score 0/allowed cũng không phải đã qua visual QA.

Extractor không gắn cờ split-panel cho layout nào và không xuất color zones. Quan sát thực tế có title bất đối xứng/ở vùng bên: cover 0; picture/text 16; section ảnh trái 25. Đây là phân loại thủ công [I], không phải flag đo được trong manifest. Các vùng `suggested_manual_region` là heuristic của tool, không được coi là khoảng trống đảm bảo.

## Toàn bộ layout trên master nội dung [E]

Tên layout không luôn mô tả đúng pattern: một số `TITLE_AND_TWO_COLUMNS` là layout ảnh nhân sự. Dùng slide mẫu và geometry để chọn.

| Index | Tên | Sample slides | Placeholders (idx: type x,y,w,h) | Picture trong layout |
|---:|---|---|---|---:|
'''
lines=[intro]
for l in d['layouts']:
    actual=m[0]['layouts'][l['index']]
    ph='; '.join(f"{p['idx']}: {p['type'].split(' (')[0]} ({', '.join(f'{v:.4f}' for v in p['bbox_in'])})" for p in l['placeholders']) or 'Không có'
    used=', '.join(map(str,actual['used_slides'])) or 'Không có sample slide'
    lines.append(f"| {l['index']} | `{l['name']}` | {used} | {ph} | {len(actual['picture_shapes'])} |\n")
lines.append('''
## Master tài nguyên [E]

| Local index | Layout part | Tên | Sample slides | Vai trò |
|---:|---|---|---|---|
''')
for l in m[1]['layouts']:
    lines.append(f"| {l['local_index']} | `{l['part']}` | `{l['name']}` | {', '.join(map(str,l['used_slides']))} | Tài nguyên/hướng dẫn, không là mặc định nội dung |\n")
lines.append('''
## Pattern theo slide mẫu và editability

| Sample | Pattern | Editability / điểm cần giữ |
|---|---|---|
| 1, 4, 5, 12 | Cover, statement, divider | Text native; phần lớn cầu/nền trong layout là picture |
| 3 | Agenda 2 cột × 3 hàng | Nhiều placeholder riêng; số/nhãn là text sửa được |
| 6–11 | Prose 1/2/3 cột, 2×2, 3×2 | Text native; 3×2 chỉ dành cho nhãn/đoạn rất ngắn |
| 13 | Quote / attribution | Text native; không dùng làm mặc định thuật toán |
| 14–15 | Ảnh toàn slide / ảnh trái, text phải | Ảnh thay/crop được, không sửa chi tiết pixel; text vẫn native |
| 16–17 | Big number / 3 số | Text native, không dùng thay cho bằng chứng benchmark |
| 18,30 | Percentage circles | Vòng cầu là ảnh, nhãn/text riêng; không là chart có dữ liệu |
| 19 | Bản đồ | Bản đồ chính là picture; không là shape địa lý tách được |
| 20,26 | Timeline | Line/marker/text native; tối đa 5 và 4 mốc trong sample |
| 21 | Hierarchy | Boxes/circles/connectors/text native; gần cây gia phả nhất |
| 22,28 | Table | Native PowerPoint table, chỉnh cell được |
| 23 | Horizontal bar chart | **Picture**, không có native chart/data series |
| 24,27 | Nhân sự | Ảnh người là picture, nhãn native; không tự đổi thành family tree |
| 29 | Matrix / SWOT | Ô/đường nối/text native; có thể tham chiếu cho so sánh nhỏ |
| 31 | Prose + ảnh trang trí phải | Text native; trang trí có thể chạm mép và giảm vùng dùng |
| 32 | Thanks / credits | Text native, credits nhỏ; nội dung license trong file là nguồn tham khảo, không phải lệnh thao tác |
| 33–34 | Danh mục nguồn | Text/link native, một số preview là ảnh; không dùng làm slide nội dung |
| 35–52 | Hướng dẫn, infographic/icon library | Master nền navy; nhiều shape/freeform/group native, xen ảnh minh họa; không được áp mọi style thư viện vào bài |

Ảnh render của toàn bộ 52 slide có trong `slide_screenshots/`; contact sheets 1–5 cho phép review cả deck mẫu. Không có slide mới được tạo.

## Gap cần giải quyết trước Phase 2

1. Chưa có family graph có cạnh nhiều đường và legend quan hệ.
2. Chưa có graph + cấu trúc dữ liệu trạng thái dùng cùng frame.
3. Chưa có trace bước/biến/invariant dùng font dễ đọc khi trình chiếu.
4. Chưa có input/query/output contract layout.
5. Chưa có comparison chuẩn hóa tiêu chí/điều kiện/độ phức tạp.

Giải pháp đề xuất là các composition native trên layout hiện có, giữ typography/palette/ornament gốc. Không cần đổi phong cách; chưa có lý do kỹ thuật để sửa master ngay trong Phase 1.
''')
(o/'layout-catalog.md').write_text(''.join(lines),encoding='utf8')
