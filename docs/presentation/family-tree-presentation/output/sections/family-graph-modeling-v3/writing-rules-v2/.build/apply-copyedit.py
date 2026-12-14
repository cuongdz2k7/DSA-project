from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree
import json, hashlib
project=Path(r'docs/presentation/family-tree-presentation')
source=project/'output/sections/family-graph-modeling-v3/writing-test-v1/family-graph-modeling-writing-test-v1.pptx'
outdir=project/'output/sections/family-graph-modeling-v3/writing-rules-v2'
out=outdir/'presentation-writing-rules-v2.pptx'
ns={'p':'http://schemas.openxmlformats.org/presentationml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
# Edits are limited to existing prose runs; SVG math, code styling, graph data, tables, shape geometry, and sources stay intact.
edits={
2:{
's02_title':['Một mô hình phục vụ hai yêu cầu'],
's02_body_prompt':['Bài toán: từ records, xây dựng mô hình quan hệ có thể truy xuất theo phạm vi của project.'],
's02_body_family':['Xác định những người và quan hệ','thuộc nhánh, hướng và số đời yêu cầu.','Kết quả dùng để trình bày gia phả.'],
's02_body_marriage':['Xét cặp người theo tiêu chí tổ tiên chung','trong ba đời của project. Kết luận cần','các đường quan hệ làm bằng chứng.'],
's02_body_reason':['Hai yêu cầu dùng cùng quan hệ, nhưng cần hai dạng kết quả khác nhau.'],
's02_body_conclusion':['Trước khi chọn mô hình, cần xác định dữ liệu nhận vào và kết quả phải trả.'],
},
3:{
's03_title':['Input ghi người và quan hệ trực tiếp'],
's03_body_prompt':['Dữ liệu giả định A–F được giữ nguyên xuyên suốt phần này.'],
's03_body_reason':['Cùng ID nối đúng người giữa','bảng người và bảng quan hệ.'],
's03_body_conclusion':['C là cha/mẹ của E; chưa phải','danh sách toàn bộ tổ tiên E.'],
's03_body_isolated':['F có mặt, chưa có quan hệ ghi nhận.'],
},
4:{
's04_title':['Output cần kết luận cùng bằng chứng'],
's04_body_prompt':['Yêu cầu truy vấn quyết định phạm vi, dạng kết quả và cách giải thích kết luận.'],
's04_body_reason':['Đường quan hệ giải thích vì sao kết luận kiểm tra được đưa ra.'],
's04_body_negative':['Không tìm thấy: chỉ kết luận không phát hiện trong dữ liệu và phạm vi đã xét.'],
},
5:{
's05_title':['Nối bản ghi để suy ra quan hệ gián tiếp'],
's05_body_prompt':['Muốn tìm đến ông/bà của E phải dùng những quan hệ nào?'],
's05_body_reason_head':['Qua một người trung gian'],
's05_body_premise2':['A và B là cha/mẹ của C.','Kết hợp qua cùng ID C để nối hai thế hệ.'],
's05_body_bridge':['Cần một mô hình diễn đạt người và chuỗi quan hệ.'],
's05_body_conclusion__prose_08':['Không cần tạo quan hệ trực tiếp mới '],
},
6:{
's06_title':['Cùng dữ liệu được ánh xạ thành graph'],
's06_body_prompt':['Mỗi người là một đỉnh; mỗi quan hệ trực tiếp là một cạnh cha/mẹ'],
's06_body_mapping':['Graph giữ nguyên dữ liệu ban đầu.'],
},
7:{
's07_title':['Hướng cạnh giữ ý nghĩa cha/mẹ–con'],
's07_body_vertex_definition':['Tập đỉnh: mỗi người là một đỉnh,','nhận diện bằng ID duy nhất.'],
's07_body_edge_definition':['Tập cạnh ghi những cặp có thứ tự.'],
's07_body_direction_reason':['Cha/mẹ ở đầu cạnh; con ở cuối.','Đảo chiều sẽ đổi nghĩa quan hệ.'],
's07_body_upward_conclusion':['Đi lên đọc ngược chiều cạnh lưu;','không đảo dữ liệu.'],
},
8:{
's08_title':['Gia phả chọn đúng người trong phạm vi'],
's08_body_prompt__prose_01':['Query minh họa: tổ tiên '],
's08_body_result_head':['Gia phả của E'],
's08_body_result':['Kết quả: E, C, A, B.'],
's08_body_reason':['Đi lên tối đa 2 cạnh nên tới C, A, B.','D là con của A/B, không là tổ tiên E.'],
's08_body_outside':['F chưa có quan hệ liên quan.'],
's08_body_conclusion':['View giữ người, cạnh và nhãn','đúng phạm vi yêu cầu.'],
},
9:{
's09_title':['Bằng chứng dẫn tới kết luận kiểm tra'],
's09_body_prompt':['Cặp E/D: kiểm tra hôn nhân cận huyết trong phạm vi ba đời của project.'],
's09_body_direction':['Đọc ngược chiều cạnh lưu.'],
's09_body_common':['Tổ tiên chung: A và B.'],
's09_body_reason':['Cả hai cùng tới A/B trong 2 cạnh.','Bằng chứng thỏa tiêu chí đã đặt.'],
's09_body_conclusion':['Phát hiện theo tiêu chí cận huyết','trong phạm vi project.'],
},
10:{
's10_title':['Chu trình có hướng gây tự mâu thuẫn'],
's10_body_reason':['Một chuỗi con cháu khép kín','đưa người xuất phát về chính mình:','người đó là tổ tiên của chính mình.'],
's10_body_general':['Lập luận đúng với mọi chu trình','có hướng, không chỉ ví dụ này.'],
's10_body_definition':['DAG: graph có hướng không có','chu trình có hướng.'],
's10_body_conclusion':['DAG là điều kiện cần, chưa thay','mọi quy tắc kiểm tra hợp lệ khác.'],
},
11:{
's11_body_tree':['Tree: mỗi đỉnh khác gốc có','một cạnh vào, toàn cây liên thông.'],
's11_body_reason':['C/D có hai cạnh vào; F tách biệt.','Graph này không thỏa cấu trúc tree.'],
's11_body_branches':['Nhiều nhánh riêng nó vẫn có thể là tree.'],
},
12:{
's12_title':['Mô hình và chỉ mục có vai trò riêng'],
's12_body_prompt':['Cùng dữ liệu quan hệ có thể được tổ chức theo các khóa truy cập khác nhau.'],
's12_body_records_body':['Ghi người và từng','quan hệ trực tiếp.'],
's12_body_graph_body':['Graph mô tả người,','quan hệ và đường đi.'],
's12_body_index_body':['Nhóm cùng tập cạnh để','phục vụ hướng truy cập.'],
's12_body_reason':['Đổi cách nhóm cạnh không thay đổi những quan hệ đã ghi nhận.'],
's12_body_implementation':['FamilyGraph',' lưu ','persons','/','edges','; builder dựng map chứa edge objects.'],
's12_body_conclusion':['Chọn khóa nhóm theo nhu cầu: lấy con hay lấy cha/mẹ trực tiếp.'],
's12_body_pseudocode_caption':['Giả mã minh họa trên ID; code thật lưu edge objects.'],
},
13:{
's13_title':['Danh sách con nhóm theo cha/mẹ'],
's13_body_prompt__prose_02':[': đưa c vào '],
's13_body_reason__prose_04':[' cùng vào hàng '],
},
14:{
's14_title':['Chỉ mục ngược hỗ trợ tra cha/mẹ'],
's14_body_prompt__prose_07':['. Cạnh dữ liệu giữ nguyên hướng.'],
's14_body_rule__prose_02':[': đưa p vào '],
's14_body_rule__prose_05':[' Tra nhiều thế hệ vẫn phải nối tiếp.'],
},
15:{
's15_title':['Bộ nhớ tăng theo số đỉnh và cạnh'],
's15_body_prompt':['Chỉ tính cấu trúc graph/chỉ mục; không đếm mọi path của query.'],
's15_body_assumptions':['Ví dụ: 6 đỉnh, 5 cạnh.','ID/tham chiếu có kích thước','hằng số.'],
's15_body_rows_explanation':['Mỗi đỉnh có một','phần quản lý danh sách.'],
's15_body_entries_explanation':['Mỗi cạnh góp đúng một','mục; tổng mục kề bằng số cạnh.'],
's15_body_constant_explanation':['Hai chỉ mục chỉ làm tăng hằng số:'],
}}
# The shape arrays above begin as source assertions. Replace with carefully edited copies below.
new={
2:{
's02_title':['Hai truy vấn dùng chung một mô hình'],
's02_body_prompt':['Từ bản ghi gia phả, project xây dựng mô hình quan hệ để truy xuất trong phạm vi yêu cầu.'],
's02_body_family':['Tìm người và quan hệ thuộc nhánh','theo hướng và số đời yêu cầu.','Dùng kết quả để trình bày gia phả.'],
's02_body_marriage':['Xét cặp người: có tổ tiên chung','trong ba đời của project.','Trả kết luận kèm đường đi làm căn cứ.'],
's02_body_reason':['Cả hai truy vấn dùng chung quan hệ cha/mẹ–con, nhưng trả kết quả khác nhau.'],
's02_body_conclusion':['Để chọn mô hình phù hợp, cần xác định dữ liệu đầu vào và kết quả cần trả.'],
},
3:{
's03_title':['Người và quan hệ trực tiếp trong đầu vào'],
's03_body_prompt':['Ví dụ A–F được giữ nguyên xuyên suốt phần này.'],
's03_body_reason':['Cùng ID giúp nối đúng người','giữa các bảng.'],
's03_body_conclusion':['C là cha/mẹ của E; quan hệ này','chưa liệt kê toàn bộ tổ tiên của E.'],
's03_body_isolated':['Chưa có cạnh nào được ghi nhận cho F.'],
},
4:{
's04_title':['Kết quả truy vấn cần kèm bằng chứng'],
's04_body_prompt':['Mỗi truy vấn phải xác định phạm vi cần xét, kết quả cần trả và căn cứ giải thích kết luận.'],
's04_body_reason':['Các đường quan hệ cho thấy căn cứ của kết luận.'],
's04_body_negative':['Không tìm thấy: chỉ kết luận chưa phát hiện tổ tiên chung trong dữ liệu và phạm vi đã xét.'],
},
5:{
's05_title':['Nối bản ghi để suy ra quan hệ gián tiếp'],
's05_body_prompt':['Muốn biết A và B là ông/bà của E, cần nối những quan hệ nào?'],
's05_body_reason_head':['Nối quan hệ qua cùng ID C'],
's05_body_premise2':['A và B là cha/mẹ của C.','Ta nối hai quan hệ tại cùng ID C.'],
's05_body_bridge':['Để suy ra quan hệ gián tiếp, cần nối các quan hệ qua ID chung.'],
's05_body_conclusion__prose_08':['Không cần thêm cạnh trực tiếp mới '],
},
6:{
's06_title':['Từ bản ghi sang graph'],
's06_body_prompt':['Mỗi người là một đỉnh; mỗi quan hệ trực tiếp là một cạnh cha/mẹ'],
's06_body_mapping':['Graph giữ nguyên các quan hệ đã ghi nhận.'],
},
7:{
's07_title':['Hướng cạnh biểu diễn quan hệ cha/mẹ–con'],
's07_body_vertex_definition':['Mỗi người là một đỉnh trong V,','được nhận diện bằng ID duy nhất.'],
's07_body_edge_definition':['Tập cạnh E chứa các cặp có thứ tự.'],
's07_body_direction_reason':['Cha/mẹ là điểm đầu; con là điểm cuối.','Đảo hướng cạnh sẽ đổi nghĩa quan hệ.'],
's07_body_upward_conclusion':['Muốn tìm tổ tiên, ta đi ngược','chiều cạnh lưu; không đổi dữ liệu.'],
},
8:{
's08_title':['Nhánh tổ tiên của E theo phạm vi truy vấn'],
's08_body_prompt':['Truy vấn minh họa: tổ tiên của ','E',', hướng ','ANCESTORS',', ba đời tính cả ','E','.'],
's08_body_result_head':['Nhánh tổ tiên của E'],
's08_body_result':['Kết quả gồm E, C, A và B.'],
's08_body_reason':['Đi lên tối đa hai cạnh tới C, A và B.','D là con của A/B, không phải tổ tiên E.'],
's08_body_outside':['Dữ liệu chưa ghi nhận cạnh nào cho F.'],
's08_body_conclusion':['Kết quả giữ đúng người, cạnh','và nhãn trong phạm vi yêu cầu.'],
},
9:{
's09_title':['Tổ tiên chung là căn cứ kiểm tra cận huyết'],
's09_body_prompt':['Cặp E/D: project kiểm tra tiêu chí cận huyết trong phạm vi ba đời.'],
's09_body_direction':['Lần ngược chiều các cạnh đã lưu.'],
's09_body_common':['Tổ tiên chung: A và B.'],
's09_body_reason':['Từ E và D, ta lần ngược đến A và B','trong tối đa hai cạnh mỗi người.'],
's09_body_conclusion':['Cặp E/D thỏa tiêu chí cận huyết','của project trong phạm vi ba đời.'],
},
10:{
's10_title':['Chu trình có hướng gây tự mâu thuẫn'],
's10_body_reason':['Chuỗi quan hệ khép kín đưa người','xuất phát trở lại chính mình;','người đó thành tổ tiên của chính mình.'],
's10_body_general':['Lập luận này áp dụng cho mọi','chu trình có hướng.'],
's10_body_definition':['DAG là graph có hướng','không chứa chu trình có hướng.'],
's10_body_conclusion':['Không có chu trình là điều kiện cần;','vẫn phải kiểm tra quy tắc hợp lệ khác.'],
},
11:{
's11_body_prompt__prose_01':['Bỏ '],
's11_body_prompt__prose_03':['; graph trở lại đúng năm cạnh ban đầu.'],
's11_body_tree':['Cây có gốc: mỗi đỉnh khác gốc','có một cạnh vào; toàn cây liên thông.'],
's11_body_reason':['C và D có hai cạnh đi vào; F','tách biệt, nên graph này không phải cây.'],
's11_body_branches':['Mỗi thành phần rời có thể là một cây.'],
's11_body_undirected__prose_02':[' tạo thành vòng'],
's11_body_undirected__prose_03':['nếu bỏ hướng, nhưng không là chu trình có hướng.'],
},
12:{
's12_title':['Bản ghi, graph và chỉ mục'],
's12_body_prompt':['Cùng các quan hệ có thể được tổ chức theo nhiều khóa truy cập.'],
's12_body_records':['Bản ghi'],
's12_body_records_body':['Lưu thông tin người và','quan hệ trực tiếp.'],
's12_body_graph_body':['Biểu diễn người,','quan hệ và đường đi.'],
's12_body_index_body':['Nhóm cạnh theo khóa','để tra cứu theo hướng cần.'],
's12_body_reason':['Thay cách nhóm cạnh không làm đổi các quan hệ đã ghi nhận.'],
's12_body_implementation':['FamilyGraph',' lưu ','persons',' và ','edges','; builder dựng map chứa edge objects.'],
's12_body_pseudocode_caption':['Giả mã nhóm ID; mã nguồn lưu các đối tượng cạnh.'],
's12_body_conclusion':['Chọn khóa theo nhu cầu: lấy con hay tra cha/mẹ trực tiếp.'],
},
13:{
's13_body_prompt__prose_02':[': thêm c vào '],
's13_body_reason__prose_04':[' đều được ghi ở hàng '],
},
14:{
's14_body_prompt__prose_07':['. Cạnh trong graph vẫn giữ hướng.'],
's14_body_rule__prose_02':[': thêm p vào '],
},
15:{
's15_body_prompt':['Chỉ tính bộ nhớ của graph và chỉ mục; không tính mọi đường đi của truy vấn.'],
's15_body_assumptions':['Ví dụ: 6 đỉnh, 5 cạnh.','Giả sử ID và tham chiếu','có kích thước hằng số.'],
's15_body_rows_explanation':['Mỗi đỉnh có một','phần quản lý danh sách.'],
's15_body_entries_explanation':['Mỗi cạnh xuất hiện đúng một lần;','tổng số mục kề bằng số cạnh.'],
's15_body_constant_explanation':['Hai chỉ mục chỉ làm tăng hằng số:'],
}}
q=lambda prefix,name:f'{{{ns[prefix]}}}{name}'
report=[]
with ZipFile(source,'r') as zin:
 entries={n:zin.read(n) for n in zin.namelist()}
 for slide_no, shapes_map in new.items():
  part=f'ppt/slides/slide{slide_no}.xml'; tree=etree.fromstring(entries[part])
  for name,new_nodes in shapes_map.items():
   found=tree.xpath('.//p:sp[p:nvSpPr/p:cNvPr[@name=$n]]',namespaces=ns,n=name)
   if len(found)!=1: raise ValueError((slide_no,name,'shape count',len(found)))
   nodes=found[0].xpath('.//a:t',namespaces=ns)
   old=[node.text or '' for node in nodes]
   if len(old)!=len(new_nodes): raise ValueError((slide_no,name,'run count',old,new_nodes))
   if old==new_nodes: continue
   for node,value in zip(nodes,new_nodes): node.text=value
   report.append({'slide':slide_no,'shape':name,'before':old,'after':new_nodes})
  entries[part]=etree.tostring(tree,xml_declaration=True,encoding='UTF-8',standalone=True)
outdir.mkdir(parents=True,exist_ok=True)
with ZipFile(out,'w',ZIP_DEFLATED) as zout:
 for n,data in entries.items(): zout.writestr(n,data)
manifest={'source':str(source),'output':str(out),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'output_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'edited_slide_count':len(set(x['slide'] for x in report)),'edited_shape_count':len(report),'edits':report}
(outdir/'editorial-copy-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'output':str(out),'slide_count':len(set(x['slide'] for x in report)),'shape_count':len(report),'slides':sorted(set(x['slide'] for x in report)),'sha256':manifest['output_sha256']},ensure_ascii=False,indent=2))



