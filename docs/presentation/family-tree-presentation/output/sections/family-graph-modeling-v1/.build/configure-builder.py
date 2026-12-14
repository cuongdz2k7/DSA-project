from pathlib import Path
root=Path(__file__).resolve().parent.parent
p=root/'.build/build-section.mjs';s=p.read_text(encoding='utf-8')
s=s.replace("prototype fixture; not Java execution","section fixture; not Java execution")
s=s.replace("graph_model nodes, N3 frames in family-graph-v1 only","graph_model nodes across N1–N9 full Family Graph Modeling section")
s=s.replace("User explicitly selected ID 14 pt; Gender 12 pt in this turn","User approved ID14/Gender12 for prototype and explicitly requested retaining the new node structure for full section")
s=s.replace("const notesBase='Prototype N1–N3 only.","const notesBase='Full Family Graph Modeling section, N1–N9.")
s=s.replace("No claims about DAG validation, adjacency list, relationship query results or runtime performance are presented.","Results and partial builds are explanatory illustrations according to the contract, not Java execution. No legal, medical or genetic diagnosis is inferred. No claim that graph is always the optimal storage method.")
s=s.replace("Ví dụ giả định · 6 người, 5 quan hệ',.89,5.04,3.60","Source: Ví dụ giả định · A–F',.89,5.04,3.20")
s=s.replace("E:[5.02,4.65]","E:[4.65,4.65]")
s=s.replace("function graph(s,edgeSubset=[],active=[]){","function graph(s,edgeSubset=[],active=[],{states={},edgeStates={}}={}){")
s=s.replace("  const aShape=s.shapes.add", "  const state=states[a.id]??(active.includes(a.id)?'active':'neutral');\n  const paint={neutral:['FFFFFF','5F6980'],active:['BFD3FF','4F7EDC'],result:['C7DFC4','6FA36A'],error:['F4C1BF','D46A63']}[state];\n  const aShape=s.shapes.add")
s=s.replace("${active.includes(a.id)?'active':'neutral'}`","${state}`")
s=s.replace("fill:'#'+(active.includes(a.id)?palette.active:palette.white)","fill:'#'+paint[0]")
s=s.replace("fill:'#'+(active.includes(a.id)?palette.activeStroke:palette.stroke)","fill:'#'+paint[1]")
s=s.replace("state:active.includes(a.id)?'active':'neutral'","state")
s=s.replace("  const anchors=from===", "  const edgeState=edgeStates[from+'_'+to]??(edgeSubset.length===1?'active':'neutral');\n  const edgeColor={neutral:'5F6980',active:'4F7EDC',result:'6FA36A',error:'D46A63'}[edgeState];\n  const anchors=from==='E'&&to==='A'?{fromSide:'left',toSide:'left'}:from===")
s=s.replace("fill:'#'+(edgeSubset.length===1?palette.activeStroke:palette.stroke)","fill:'#'+edgeColor")
s=s.replace("shapeId:a.id,route:","shapeId:a.id,state:edgeState,route:")
s=s.replace("Dừng tại đây, chưa trình bày query, DAG hoặc adjacency list.","Tiếp theo dùng cùng mô hình để chỉ rõ phạm vi và bằng chứng của hai ứng dụng truy vấn.")
start=s.index("await fs.writeFile(path.join(root,'fixture.json')")
end=s[start:]
end=end.replace("scope:['N1','N2','N3']","scope:['N1','N2','N3','N4','N5','N6','N7','N8','N9']").replace("prototypeOnly:true","sectionComplete:true")
append=r'''
// N4 — same model, different queries; only final results/evidence, no algorithm trace.
{
 const s=slide('N4','ancestor-view','Phạm vi query chọn một phần graph','Tổ tiên của E · 3 đời tính cả E · hướng ANCESTORS.',
 'Mô hình giữ nguyên sáu người và năm quan hệ. View tổ tiên của E có E,C,A,B và ba cạnh liên quan. D không phải tổ tiên của E; F chưa có quan hệ được ghi nhận. Minh họa kết quả theo contract, không là output đã chạy. DESCENDANTS đi xuống; BOTH hợp hai hướng theo phạm vi, không đi đổi hướng tùy ý.',
 'Hiểu query tạo một view có phạm vi, không lấy toàn bộ thành phần liên thông.');
 graph(s,edges,[],{states:{A:'result',B:'result',C:'result',E:'result'},edgeStates:{A_C:'result',B_C:'result',C_E:'result'}});
 txt(s,'body_query_head','Gia phả của E',.89,1.88,3.1,.36,{font:'Prata',size:20});
 ['Người: E, C, A, B.','E: bản thân.','C: cha/mẹ.','A, B: ông/bà.','D, F: ngoài view này.'].forEach((t,i)=>txt(s,'body_query_'+i,t,.89,2.50+i*.39,3.2,.30));
 txt(s,'body_legend','Xanh lá: thuộc kết quả',.89,4.61,3.2,.28);
}
{
 const s=slide('N4','common-A','Đường đi cung cấp bằng chứng','E và D có tổ tiên chung trong phạm vi 3 đời được ghi nhận không?',
 'Reset kết quả query trước. Đọc ngược chiều lưu cạnh: E lên C rồi A, D lên A. A là một tổ tiên chung; đây mới là một nhánh chứng minh, chưa khẳng định tìm hết. Graph vẫn lưu các cạnh cha/mẹ→con, không thêm E→C hoặc D→A thành cạnh mới.',
 'Phân biệt kết luận về quan hệ với đường đi làm bằng chứng.');
 graph(s,edges,[],{states:{A:'result',C:'active',D:'active',E:'active'},edgeStates:{A_C:'active',A_D:'active',C_E:'active'}});
 txt(s,'body_common_head','Qua tổ tiên A',.89,1.88,3.2,.36,{font:'Prata',size:20});
 ['Đọc lên tổ tiên:','E → C → A','D → A','Mới một nhánh chứng minh.','Còn nhánh nào khác?'].forEach((t,i)=>txt(s,'body_common_'+i,t,.89,2.45+i*.39,3.2,.30));
}
{
 const s=slide('N4','common-AB','Hai tổ tiên chung có đủ bằng chứng','Cùng dữ liệu, cùng giới hạn: E/D, tối đa 2 cạnh đi lên từ mỗi người.',
 'Tổ tiên chung trong ví dụ là A và B. Các path theo contract: E-C-A; D-A; E-C-B; D-B. Mỗi path đi từ source lên ancestor ngược cạnh lưu, dài tối đa hai cạnh vì ba đời tính cả source. Không suy ra tỷ lệ di truyền hoặc kết luận cận huyết pháp luật/y khoa.',
 'Thấy tập tổ tiên chung và toàn bộ bốn đường chứng minh trong phạm vi.');
 graph(s,edges,[],{states:{A:'result',B:'result',D:'active',E:'active'},edgeStates:Object.fromEntries(edges.map(([a,b])=>[a+'_'+b,'active']))});
 txt(s,'body_common_head','Tổ tiên chung: A, B',.89,1.88,3.4,.36,{font:'Prata',size:20});
 ['Đọc lên tổ tiên:','E → C → A; D → A','E → C → B; D → B','Mỗi path không quá 2 cạnh.'].forEach((t,i)=>txt(s,'body_common_'+i,t,.89,2.48+i*.40,3.4,.30));
 txt(s,'body_common_result','Xanh lá: tổ tiên chung',.89,4.47,3.3,.28);
}
{
 const s=slide('N4','query-contracts','Hai query trả hai dạng kết quả','Cùng graph nền; câu hỏi quyết định phạm vi và bằng chứng cần trả.',
 'Family query có target, số đời và hướng ANCESTORS/DESCENDANTS/BOTH; trả người, quan hệ và nhãn so với target. Relationship query dùng phạm vi ba đời của project; trả tổ tiên chung, paths và evidence. Không tìm thấy trong phạm vi không có nghĩa không có quan hệ ngoài phạm vi hoặc dữ liệu chưa ghi. Đây không là kết luận theo pháp luật/y khoa.',
 'Chốt khác biệt giữa family view và tổ tiên chung, cùng giới hạn kết luận.');
 table(s,'query_summary',[['Truy vấn','Kết quả trên ví dụ','Bằng chứng / cấu trúc'],['Tổ tiên E, 3 đời','E, C, A, B','Người, cạnh, nhãn'],['Tổ tiên chung E/D','A, B','4 đường đi + quan hệ']],.89,2.05,8.23,.50,[2.50,2.50,3.23]);
 txt(s,'body_limit_head','Kết luận có giới hạn',.89,3.93,6,.37,{font:'Prata',size:20});
 txt(s,'body_limit1','Chỉ trong dữ liệu và phạm vi truy vấn đã định nghĩa.',.89,4.40,8,.29);
 txt(s,'body_limit2','Không phải kết luận cận huyết theo pháp luật hoặc y khoa.',.89,4.73,8,.29);
}
// N5 — one explicit counterexample, followed by restoration of the base graph.
{
 const s=slide('N5','counterexample','Một cạnh có thể làm sai nghĩa tổ tiên','Phản ví dụ giả định: thêm E → A; đây không phải dữ liệu gốc.',
 'Từ A→C→E, thêm E→A tạo chu trình có hướng A→C→E→A. A trở thành tổ tiên của chính A, trái ý nghĩa quan hệ tổ tiên. Cạnh đỏ là giả định dùng để phản chứng; không thêm nó vào fixture gốc. Chưa nói cách phát hiện chu trình bằng thuật toán.',
 'Hiểu vì sao mô hình gia phả phải tránh chu trình có hướng.');
 graph(s,[...edges,['E','A']],['A','C','E'],{edgeStates:{A_C:'active',C_E:'active',E_A:'error'}});
 txt(s,'body_cycle_head','Đọc theo mũi tên',.89,1.88,3.3,.36,{font:'Prata',size:20});
 ['A → C → E → A','A trở thành tổ tiên','của chính mình.','Đỏ: cạnh giả định E → A.','Cấu trúc này không hợp lệ.'].forEach((t,i)=>txt(s,'body_cycle_'+i,t,.89,2.50+i*.39,3.35,.30));
}
{
 const s=slide('N5','restored-DAG','DAG loại chu trình có hướng','Đã bỏ cạnh giả định E → A; trở về đúng 5 quan hệ gốc.',
 'Graph gốc không có chu trình có hướng nên là DAG. DAG là directed acyclic graph. Đây là điều kiện cần, không thay cho các ràng buộc ID, cạnh, query và nghiệp vụ khác. Tên DAG xuất hiện sau khi người nghe đã thấy mâu thuẫn cần tránh.',
 'Chốt định nghĩa DAG và khôi phục dữ liệu trước khi so sánh tree.');
 graph(s,edges);
 txt(s,'body_dag_head','DAG',.89,1.88,3.3,.36,{font:'Prata',size:20});
 ['Đồ thị có hướng','không có chu trình có hướng.','Đây là điều kiện cần,','chưa thay mọi quy tắc','kiểm tra dữ liệu khác.'].forEach((t,i)=>txt(s,'body_dag_'+i,t,.89,2.50+i*.39,3.35,.30));
}
// N6 — multiple parents, ignored orientation, disconnected component.
{
 const s=slide('N6','multiple-parents','Một người có thể có nhiều phụ huynh','So sánh với cây có gốc, cạnh hướng từ gốc xuống con.',
 'C có hai cạnh vào A→C và B→C. Trong cây có gốc hướng ra, mỗi đỉnh không gốc có một parent. Mô hình gia phả của project không buộc một parent hoặc một gốc duy nhất. Không suy từ nhiều phụ huynh ra chu trình có hướng.',
 'Hiểu vì sao DAG không mặc định là rooted tree.');
 graph(s,edges,['A','B','C'],{edgeStates:{A_C:'active',B_C:'active'}});
 txt(s,'body_tree_head','Hai phụ huynh của C',.89,1.88,3.4,.36,{font:'Prata',size:20});
 ['A → C và B → C.','Giữ một người C,','giữ đủ hai quan hệ.','Không nhân đôi C','để ép hình thành cây.'].forEach((t,i)=>txt(s,'body_tree_'+i,t,.89,2.48+i*.39,3.4,.30));
}
{
 const s=slide('N6','ignore-orientation','Bỏ hướng làm đổi cách đọc vòng','Giữ nguyên arrowhead: chỉ đang đối chiếu cách đọc có hướng và bỏ hướng.',
 'A-C-B-D-A khép kín nếu bỏ hướng. Nó không phải đường có hướng: từ C không có cạnh đi đến B, và từ D không có cạnh đi đến A. Cạnh giao nhau cũng không tạo node hoặc quan hệ mới. Không xóa hoặc đảo arrowhead để minh họa.',
 'Phân biệt vòng trong graph bỏ hướng với chu trình có hướng.');
 graph(s,edges,[],{edgeStates:{A_C:'active',B_C:'active',A_D:'active',B_D:'active'}});
 txt(s,'body_orientation_head','Nếu bỏ qua hướng',.89,1.88,3.3,.36,{font:'Prata',size:20});
 ['A — C — B — D — A','Có vòng khi bỏ hướng.','Không có cạnh C → B.','Không có cạnh D → A.','Không là chu trình có hướng.'].forEach((t,i)=>txt(s,'body_orientation_'+i,t,.89,2.48+i*.39,3.4,.30));
}
{
 const s=slide('N6','isolated-F','Không liên thông vẫn có thể hợp lệ','F có bản ghi người, chưa có quan hệ nào được ghi nhận.',
 'F là một đỉnh không có cạnh trong ví dụ, không được xóa chỉ để làm sơ đồ gọn. Dữ liệu có thể chứa nhiều thành phần không liên thông. Không khẳng định F không có họ hàng trong thực tế; chỉ nói về dữ liệu đang có. Giữ F cho cả adjacency lists phía sau.',
 'Nhận ra mô hình không bắt buộc liên thông hoặc có một gốc.');
 graph(s,edges,['F']);
 txt(s,'body_f_head','Vẫn phải giữ F',.89,1.88,3.3,.36,{font:'Prata',size:20});
 ['Có người F trong dữ liệu.','Chưa ghi nhận cạnh của F.','Graph không bắt buộc','là một cây liên thông.','Không kết luận ngoài dữ liệu.'].forEach((t,i)=>txt(s,'body_f_'+i,t,.89,2.48+i*.39,3.4,.30));
}
// N7 — outgoing adjacency list, explicit partial-build marker.
const childrenFull=[['ID','children'],['A','C, D'],['B','C, D'],['C','E'],['D','∅'],['E','∅'],['F','∅']];
const parentsFull=[['ID','parents'],['A','∅'],['B','∅'],['C','A, B'],['D','A, B'],['E','C'],['F','∅']];
function adjFrame(step,state,title,prompt,values,selectedEdges,activeRows,speech,goal,bottom){
 const s=slide(step,state,title,prompt,speech,goal);
 txt(s,'body_adj_head',step==='N7'?'Danh sách con':'Danh sách cha/mẹ',.89,1.75,3.4,.36,{font:'Prata',size:20});
 table(s,step==='N7'?'children':'parents',values,.89,2.16,2.90,.35,[.70,2.20],activeRows);
 graph(s,edges,[],{edgeStates:Object.fromEntries(selectedEdges.map(([a,b])=>[a+'_'+b,'active']))});
 txt(s,'body_adj_note',bottom,.89,4.75,3.4,.27);
 return s;
}
adjFrame('N7','children-first','Nhóm cạnh theo người cha/mẹ','Đang dựng children: đã xét 1/5 cạnh, A → C.',
 [['ID','children'],['A','C'],...['B','C','D','E','F'].map(id=>[id,'Chưa dựng'])],[['A','C']],[1],
 'Mỗi cạnh p→c đưa c vào children[p]. Đang dựng mới một trong năm cạnh, A chưa được xem là hoàn tất. Chưa dựng khác với danh sách rỗng; không dùng ∅ cho hàng chưa xử lý. Đây là minh họa xây biểu diễn, không là execution trace.',
 'Thấy một cạnh được tổ chức vào outgoing adjacency list.','p → c: thêm c vào children[p]');
adjFrame('N7','children-A','Một hàng gom nhiều người con','Đang dựng children: đã xét A → C và A → D, chưa dựng các hàng khác.',
 [['ID','children'],['A','C, D'],...['B','C','D','E','F'].map(id=>[id,'Chưa dựng'])],[['A','C'],['A','D']],[1],
 'Hai cạnh cùng đầu A được nhóm vào một danh sách, không sinh người A thứ hai. Giữ graph gốc và mọi cạnh; highlight chỉ những cạnh đang đối chiếu với hàng A.',
 'Hiểu grouping theo khóa và tổng mục láng giềng.','children[A] = [C, D]');
adjFrame('N7','children-complete','Danh sách kề giữ đủ năm cạnh','Đã dựng children đầy đủ; ∅ nghĩa là không có con được ghi nhận.',
 childrenFull,[],[],
 'A có C,D; B có C,D; C có E; D,E,F rỗng. Sáu hàng ID và tổng năm mục láng giềng. Đây là biểu diễn khái niệm bằng ID; source FamilyTreeBuilder dùng childrenByParent chứa các ParentChildEdge.',
 'Đọc adjacency list hoàn chỉnh và giữ đỉnh không có cạnh.','Không tạo quan hệ mới.');
// N8 — reverse index, then full table.
{
 const s=adjFrame('N8','parents-first','Cùng cạnh cho hai cách tra cứu','Cạnh dữ liệu vẫn là C → E; chỉ mục ngược đặt C dưới khóa E.',
 [['ID','parents'],...['A','B','C','D'].map(id=>[id,'Chưa dựng']),['E','C'],['F','Chưa dựng']],[['C','E']],[5],
 'Quay lại nhu cầu tìm cha/mẹ của E. Có thể quét records; nếu tạo parents, cùng cạnh C→E được tổ chức dưới E. children[C]=[E], parents[E]=[C]. Không thêm hoặc đảo cạnh trong graph.',
 'Hiểu chỉ mục ngược thay cách truy cập chứ không thay quan hệ.','parents[E] = [C]');
 txt(s,'body_local_compare','children[C] = [E]',.89,1.98,3.3,.25);
}
adjFrame('N8','parents-complete','Chỉ mục ngược giữ nguyên quan hệ','parents hỗ trợ lấy cha/mẹ trực tiếp; nhiều thế hệ vẫn cần truy xuất tiếp.',
 parentsFull,[],[],
 'A,B rỗng; C,D có A,B; E có C; F rỗng. Theo source, FamilyGraph lưu persons/edges và builder dựng chỉ mục hai chiều; không nói FamilyGraph đã chứa adjacency lists. Tra một list không đồng nghĩa tìm mọi tổ tiên trong O(1).',
 'Đọc chỉ mục ngược đầy đủ và phân biệt model với cấu trúc tra cứu.','Cùng 5 quan hệ, khóa tra khác.');
// N9 — count actual stored entries, then both indexes and scoped conclusion.
{
 const s=slide('N9','one-index-memory','Bộ nhớ theo đỉnh và cạnh','Đếm cấu trúc graph/chỉ mục; coi ID và tham chiếu có kích thước hằng số.',
 'Đặt n=|V|, m=|E|. Một adjacency list có phần quản lý n hàng và tổng m mục láng giềng. Trong ví dụ n=6,m=5. O(n+m) là bộ nhớ cấu trúc, không phải số byte của mọi thuộc tính hoặc bộ nhớ mọi thuật toán. Không suy từ việc đọc một hàng sang độ phức tạp tìm toàn bộ tổ tiên.',
 'Hiểu O(n+m) từ phép đếm cụ thể, không học thuộc công thức.');
 table(s,'children',childrenFull,.89,2.10,2.90,.35,[.70,2.20]);
 txt(s,'body_memory_head','Đếm những gì đã lưu',4.28,1.90,4.7,.36,{font:'Prata',size:20});
 ['n = |V| = 6 người','m = |E| = 5 quan hệ','Quản lý các hàng: O(n)','Tổng mục láng giềng: O(m)'].forEach((t,i)=>txt(s,'body_memory_'+i,t,4.28,2.55+i*.43,4.7,.30));
 txt(s,'body_memory_sum','O(n + m)',4.28,4.38,4.7,.40,{font:'Prata',size:20});
}
{
 const s=slide('N9','two-index-memory','Hai chỉ mục vẫn tốn O(n+m)','Mỗi chỉ mục tham chiếu cùng 5 quan hệ; không phát sinh 10 quan hệ mới.',
 'children và parents mỗi bên sáu hàng và năm mục láng giềng. Hai chỉ mục tăng hằng số nên vẫn O(n+m), kể cả giữ thêm danh sách cạnh gốc. Records vẫn là dữ liệu nền; graph làm rõ người và quan hệ; chỉ mục hỗ trợ truy xuất theo hai chiều. Không tuyên bố graph tối ưu hơn mọi storage khác. Kết thúc phần Family Graph Modeling, không chuyển thuật toán truy vấn chi tiết.',
 'Khép mạch records→graph→chỉ mục→truy xuất và giới hạn chi phí.');
 txt(s,'body_child_head','children',.89,1.73,2.7,.36,{font:'Prata',size:20});
 txt(s,'body_parent_head','parents',3.98,1.73,2.7,.36,{font:'Prata',size:20});
 table(s,'children',childrenFull,.89,2.16,2.70,.35,[.65,2.05]);
 table(s,'parents',parentsFull,3.98,2.16,2.70,.35,[.65,2.05]);
 txt(s,'body_total_head','Cùng dữ liệu',7.15,1.90,2.0,.36,{font:'Prata',size:20});
 ['2 × 6 hàng ID','2 × 5 mục kề','Tăng hằng số.','Vẫn O(n + m).','Records → graph','→ chỉ mục tra cứu.'].forEach((t,i)=>txt(s,'body_total_'+i,t,7.15,2.50+i*.36,2.02,.28));
}
'''
s=s[:start]+append+end
p.write_text(s,encoding='utf-8')
print('Configured full-section builder')
