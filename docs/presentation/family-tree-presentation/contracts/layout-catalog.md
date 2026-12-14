> **Phạm vi Phase 1:** tài liệu phân tích/đề xuất được bảo toàn; không phải ruleset chính thức. Phase 2 chưa thực hiện, chưa có quy tắc nào được phê duyệt bằng việc di chuyển file.

# Layout Catalog & Gap Analysis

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
| 0 | `TITLE` | 1 | 0: CENTER_TITLE (0.8640, 1.3145, 4.9528, 3.5538); 1: SUBTITLE (6.3588, 3.9500, 2.7772, 0.8911) | 3 |
| 1 | `SECTION_HEADER` | 5 | 0: TITLE (0.8633, 3.0763, 5.5420, 1.9587); 2: TITLE (0.9467, 0.8471, 1.8068, 1.5000) | 5 |
| 2 | `TITLE_AND_BODY` | Không có sample slide | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263); 1: BODY (0.7874, 1.3296, 8.4252, 0.4400) | 3 |
| 3 | `TITLE_AND_TWO_COLUMNS` | Không có sample slide | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263); 1: SUBTITLE (5.5285, 4.0411, 2.7402, 0.6263); 2: SUBTITLE (1.7315, 4.0411, 2.7402, 0.6263); 3: SUBTITLE (5.5285, 3.4148, 2.7402, 0.6263); 4: SUBTITLE (1.7313, 3.4148, 2.7402, 0.6263) | 0 |
| 4 | `TITLE_ONLY` | 18, 21, 26, 28 | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263) | 2 |
| 5 | `ONE_COLUMN_TEXT` | Không có sample slide | 0: TITLE (0.7874, 0.4867, 8.4327, 0.6263); 1: SUBTITLE (0.7800, 1.9276, 4.6969, 2.0876) | 4 |
| 6 | `MAIN_POINT` | 12 | 0: TITLE (0.7800, 1.4295, 6.1319, 2.7661) | 3 |
| 7 | `SECTION_TITLE_AND_DESCRIPTION` | 4 | 0: TITLE (1.0577, 0.8501, 5.3291, 1.2986); 1: SUBTITLE (1.0577, 2.3188, 5.3291, 0.7339) | 7 |
| 8 | `CAPTION_ONLY` | 14 | 2: PICTURE (0.0000, 0.0000, 10.0000, 5.6250); 0: TITLE (0.7874, 4.3903, 8.4252, 0.6263) | 0 |
| 9 | `BIG_NUMBER` | 16 | 0: TITLE (2.0284, 3.3483, 7.1916, 1.1430); 1: SUBTITLE (2.0284, 4.4914, 7.1916, 0.5436) | 1 |
| 10 | `BLANK` | Không có sample slide | Không có | 0 |
| 11 | `TITLE_ONLY_1` | 19, 22, 29, 33 | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263) | 2 |
| 12 | `TITLE_ONLY_2` | 20, 23, 30, 34 | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263) | 2 |
| 13 | `BLANK_1_1_1_1_1_1` | 3 | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263); 2: TITLE (0.8707, 1.7154, 0.8035, 0.6401); 3: TITLE (0.8707, 3.0090, 0.8035, 0.6401); 4: TITLE (4.4894, 1.7154, 0.8035, 0.6401); 5: TITLE (0.8707, 4.3025, 0.8035, 0.6401); 6: TITLE (4.4894, 3.0090, 0.8035, 0.6401); 7: TITLE (4.4894, 4.3025, 0.8035, 0.6401); 1: SUBTITLE (1.7874, 1.6231, 2.5213, 0.8248); 8: SUBTITLE (5.4060, 1.6231, 2.5213, 0.8248); 9: SUBTITLE (5.4060, 2.9166, 2.5213, 0.8248); 13: SUBTITLE (1.7874, 2.9166, 2.5213, 0.8248); 14: SUBTITLE (1.7874, 4.2102, 2.5213, 0.8248); 15: SUBTITLE (5.4060, 4.2102, 2.5213, 0.8248) | 4 |
| 14 | `BLANK_1_1` | 13 | 0: TITLE (3.3381, 2.7487, 5.8819, 0.7238); 1: SUBTITLE (1.7262, 0.5900, 7.4938, 2.0377) | 2 |
| 15 | `ONE_COLUMN_TEXT_1` | 7 | 0: TITLE (0.7874, 0.4867, 8.4327, 0.6263); 1: SUBTITLE (0.7800, 1.9276, 4.6969, 2.0876) | 4 |
| 16 | `CUSTOM` | 15 | 0: TITLE (4.5677, 1.1960, 3.8491, 1.8130); 1: SUBTITLE (4.5677, 3.3328, 3.8491, 1.2208); 2: PICTURE (0.7800, 0.5838, 3.1824, 4.4573) | 3 |
| 17 | `TITLE_AND_TWO_COLUMNS_1` | 8 | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263); 1: SUBTITLE (5.4425, 2.5644, 2.7700, 1.8100); 2: SUBTITLE (1.7875, 2.5644, 2.7700, 1.8100); 3: SUBTITLE (1.7875, 1.9532, 2.7700, 0.6112); 4: SUBTITLE (5.4425, 1.9532, 2.7700, 0.6112) | 2 |
| 18 | `TITLE_AND_TWO_COLUMNS_1_1` | 6 | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263); 1: SUBTITLE (5.4633, 1.9071, 3.7493, 2.3465); 2: SUBTITLE (0.7874, 1.9071, 3.7493, 2.3465) | 3 |
| 19 | `TITLE_AND_TWO_COLUMNS_1_1_1` | 31 | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263); 1: SUBTITLE (0.7874, 1.3932, 6.0991, 1.5299); 2: SUBTITLE (0.7874, 2.9788, 6.0991, 1.5299) | 3 |
| 20 | `CUSTOM_6` | 9 | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263); 1: SUBTITLE (0.7875, 2.5811, 2.5213, 1.4301); 2: SUBTITLE (3.7394, 2.5811, 2.5213, 1.4301); 3: SUBTITLE (6.6913, 2.5811, 2.5213, 1.4301); 4: SUBTITLE (0.7875, 1.8593, 2.5213, 0.7218); 5: SUBTITLE (3.7394, 1.8593, 2.5213, 0.7218); 6: SUBTITLE (6.6913, 1.8593, 2.5213, 0.7218) | 3 |
| 21 | `CUSTOM_5` | 10 | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263); 1: SUBTITLE (0.7800, 1.9960, 3.0741, 1.0443); 2: SUBTITLE (4.9648, 1.9960, 3.0741, 1.0443); 3: SUBTITLE (0.7800, 3.8120, 3.0741, 1.0443); 4: SUBTITLE (4.9648, 3.8120, 3.0741, 1.0443); 5: SUBTITLE (0.7800, 1.5918, 3.0741, 0.4124); 6: SUBTITLE (0.7800, 3.4079, 3.0741, 0.4124); 7: SUBTITLE (4.9647, 1.5918, 3.0741, 0.4124); 8: SUBTITLE (4.9647, 3.4079, 3.0741, 0.4124) | 2 |
| 22 | `CUSTOM_7` | 11 | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263); 1: SUBTITLE (0.7874, 1.8703, 2.1719, 1.2087); 2: SUBTITLE (3.9140, 1.8703, 2.1719, 1.2087); 3: SUBTITLE (0.7874, 3.7625, 2.1719, 1.2087); 4: SUBTITLE (3.9140, 3.7625, 2.1719, 1.2087); 5: SUBTITLE (7.0407, 1.8703, 2.1719, 1.2087); 6: SUBTITLE (7.0407, 3.7625, 2.1719, 1.2087); 7: SUBTITLE (0.7874, 1.4614, 2.1719, 0.4124); 8: SUBTITLE (3.9140, 1.4614, 2.1719, 0.4124); 9: SUBTITLE (7.0407, 1.4614, 2.1719, 0.4124); 13: SUBTITLE (0.7874, 3.3501, 2.1719, 0.4124); 14: SUBTITLE (3.9140, 3.3501, 2.1719, 0.4124); 15: SUBTITLE (7.0407, 3.3501, 2.1719, 0.4124) | 2 |
| 23 | `TITLE_AND_TWO_COLUMNS_2` | 27 | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263); 1: SUBTITLE (5.0551, 2.3354, 2.6302, 0.6263); 2: SUBTITLE (2.3070, 2.3354, 2.6302, 0.6263); 3: SUBTITLE (5.0551, 1.7091, 2.6302, 0.6263); 4: SUBTITLE (2.3068, 1.7091, 2.6302, 0.6263); 5: SUBTITLE (5.0551, 4.4087, 2.6302, 0.6263); 6: SUBTITLE (2.3070, 4.4087, 2.6302, 0.6263); 7: SUBTITLE (5.0551, 3.7824, 2.6302, 0.6263); 8: SUBTITLE (2.3068, 3.7824, 2.6302, 0.6263) | 2 |
| 24 | `CUSTOM_8` | 17 | 0: TITLE (4.0835, 0.5900, 5.1365, 0.8409); 1: SUBTITLE (4.0835, 1.3949, 5.1365, 0.5098); 2: TITLE (4.0835, 2.1551, 5.1365, 0.8409); 3: SUBTITLE (4.0835, 2.9600, 5.1365, 0.5098); 4: TITLE (4.0835, 3.7203, 5.1365, 0.8409); 5: SUBTITLE (4.0835, 4.5252, 5.1365, 0.5098) | 1 |
| 25 | `SECTION_HEADER_1` | 25 | 0: TITLE (3.5586, 3.0763, 5.5420, 1.9587); 2: TITLE (3.6420, 1.4890, 1.8068, 1.5000) | 4 |
| 26 | `CUSTOM_3_1` | 32 | 0: TITLE (0.7800, 0.5900, 4.8645, 1.1578); 1: SUBTITLE (0.7800, 1.7701, 4.8645, 1.1578) | 3 |
| 27 | `CUSTOM_9` | Không có sample slide | Không có | 2 |
| 28 | `CUSTOM_9_1` | Không có sample slide | Không có | 2 |
| 29 | `TITLE_AND_BODY_1` | 2 | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263); 1: BODY (0.7874, 1.3296, 8.4252, 0.4400) | 3 |
| 30 | `TITLE_AND_TWO_COLUMNS_3` | 24 | 0: TITLE (0.7874, 0.4867, 8.4252, 0.6263); 1: SUBTITLE (5.5285, 4.0411, 2.7402, 0.6263); 2: SUBTITLE (1.7315, 4.0411, 2.7402, 0.6263); 3: SUBTITLE (5.5285, 3.4148, 2.7402, 0.6263); 4: SUBTITLE (1.7313, 3.4148, 2.7402, 0.6263) | 0 |

## Master tài nguyên [E]

| Local index | Layout part | Tên | Sample slides | Vai trò |
|---:|---|---|---|---|
| 0 | `/ppt/slideLayouts/slideLayout32.xml` | `BLANK` | 40, 41, 42, 43, 44, 46, 47, 48, 49, 52 | Tài nguyên/hướng dẫn, không là mặc định nội dung |
| 1 | `/ppt/slideLayouts/slideLayout33.xml` | `CUSTOM` | 35, 36, 37, 38, 39, 45, 50, 51 | Tài nguyên/hướng dẫn, không là mặc định nội dung |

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
