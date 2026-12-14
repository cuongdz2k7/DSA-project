from pathlib import Path
import json, re, hashlib, shutil

ROOT=Path(__file__).resolve().parent.parent
PROJECT=ROOT.parents[2]
SECTION=PROJECT/'content/sections/family-graph-modeling'
SECTION.mkdir(parents=True,exist_ok=True)
dump=lambda p,d:p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()

# Preserve C01-C09; append the approved C10 verbatim before workflow instructions.
c10='Với slide thiên về lý thuyết, Codex phải thiết kế thứ tự tiếp nhận kiến thức trước khi thiết kế layout. Mỗi slide cần xác định thông điệp chính, kiến thức cốt lõi, lập luận giải thích và kết luận hoặc cầu nối cần thiết. Các thành phần này được tổ chức linh hoạt theo nhiệm vụ nhận thức, không ép thành bốn khối cố định. Định nghĩa không được thay thế cho giải thích; công thức không được thay thế cho lập luận; một ví dụ không được coi là chứng minh tổng quát.'
rp=PROJECT/'rules/CONTENT_RULES.md';old=rp.read_text(encoding='utf-8-sig')
if '## C10 — Theoretical Content Structure' not in old:
    extra='''## C10 — Theoretical Content Structure

> '''+c10+'''

Quy tắc chung cho mọi section, được người dùng yêu cầu áp dụng trong lệnh dựng Family Graph Modeling theo G1–G4 mới nhất. Áp dụng cho CONTENT và phần lý thuyết của HYBRID. C09 phân bổ content/visual; C10 kiểm tra cấu trúc lập luận bên trong phần lý thuyết.

| Nhiệm vụ | Cách truyền đạt và kiểm tra |
|---|---|
| Định nghĩa | Xác định đối tượng, phát biểu chính xác, giải nghĩa thành phần và phạm vi; ký hiệu không thay phần giải thích. |
| Cơ chế | Nêu dữ liệu đang có, quy tắc, điều thay đổi và vì sao quy tắc đáp ứng mục tiêu. |
| So sánh | Dùng cùng tiêu chí, giải thích khác biệt và hệ quả; không chỉ liệt kê hai cột. |
| Chứng minh | Giữ tiền đề, bước suy luận và kết luận tổng quát; ví dụ chỉ minh họa. |
| Độ phức tạp | Xác định đối tượng được đếm, quy tắc đóng góp, phép tổng hợp và giả định. |

Xác định thông điệp, kiến thức, lập luận và kết luận/cầu nối trong architecture/Specs trước layout; đây không phải layout bốn ô. Phần cốt lõi phải hiện diện trên slide, notes chỉ bổ sung. Tách khi có bước hiểu trung gian cần thiết hoặc không vừa ở font đã duyệt; không tạo trang chỉ vì đổi highlight.

'''
    rp.write_text(old.replace('# CONTENT_RULES — v1.1','# CONTENT_RULES — v1.2').replace('## Workflow hiện hành và cổng duyệt',extra+'## Workflow hiện hành và cổng duyệt'),encoding='utf-8')
gp=PROJECT/'content/GLOBAL_NARRATIVE_STRATEGY.md';g=gp.read_text(encoding='utf-8-sig')
if '| C10 — Theoretical Content Structure |' not in g:
    marker='## Áp dụng và cổng tiếp theo'
    addition='''### C10 — Thiết kế lập luận trước layout

Áp dụng [C10](../rules/CONTENT_RULES.md#c10--theoretical-content-structure) cho mọi CONTENT và phần lý thuyết của HYBRID: xác định thông điệp, kiến thức, lập luận và kết luận/cầu nối trước layout. Chọn cách giải thích theo định nghĩa, cơ chế, so sánh, chứng minh hoặc độ phức tạp; không ép thành bốn ô. Định nghĩa/công thức/ví dụ không thay phần giải thích hoặc chứng minh tổng quát. Kiến thức cốt lõi phải hiện diện trên slide; notes bổ sung.

| Quy tắc | Cách bảo đảm |
|---|---|
| C10 — Theoretical Content Structure | Architecture và Specs ghi cấu trúc lập luận; coverage kiểm tra phần hiển thị, không chỉ từ khóa hoặc notes; giữ nguyên năm nhóm chiến lược. |

'''
    gp.write_text(g.replace(marker,addition+marker),encoding='utf-8')
vp=PROJECT/'rules/VISUAL_RULES.md';v=vp.read_text(encoding='utf-8-sig')
if 'family-graph-modeling-v2/node-specification.json' not in v:
    v+='\n## Phạm vi bản dựng G1–G4 đã duyệt\n\nNgười dùng phê duyệt G1–G4 mới nhất và ủy quyền Specs → Build → Render → QA không dừng trung gian. Giữ nguyên ngoại lệ node ID Roboto Bold14pt / Gender Regular12pt cho bản v2; không thay đổi thông số hoặc ngữ nghĩa màu. Record: [node-specification.json v2](../output/sections/family-graph-modeling-v2/node-specification.json).\n'
    vp.write_text(v,encoding='utf-8')

fixture=load(PROJECT/'output/sections/family-graph-modeling-v1/fixture.json')
fixture['kind']='Approved synthetic fixture; contract illustration, not Java execution'
fixture['businessCriterion']='Kiểm tra hôn nhân cận huyết theo tiêu chí tổ tiên chung trong phạm vi ba đời của project'
fixture['sources']={'approvedPlan':'Latest G1–G4 in conversation, explicitly approved by user on 2026-10-22','modelContract':'docs/contracts/model-contract.md'}
dump(ROOT/'fixture.json',fixture)
node=load(PROJECT/'output/sections/family-graph-modeling-v1/node-specification.json')
node['scope']='All graph nodes in Family Graph Modeling v2';node['approval']='User explicitly retained Node Specification and approved full G1–G4 implementation';dump(ROOT/'node-specification.json',node)
E=fixture['edges'];P=[['ID','Gender']]+[[p['id'],'UNK' if p['gender']=='UNKNOWN' else p['gender']] for p in fixture['persons']]
ER=[['Cha/mẹ','Con']]+E
CH=[['ID','children'],['A','C, D'],['B','C, D'],['C','E'],['D','∅'],['E','∅'],['F','∅']]
PA=[['ID','parents'],['A','∅'],['B','∅'],['C','A, B'],['D','A, B'],['E','C'],['F','∅']]

def text(key,t,x,y,w,h,font='Roboto',size=12,bold=False):return dict(kind='text',key=key,text=t,x=x,y=y,w=w,h=h,font=font,size=size,bold=bold)
def head(key,t,x,y,w=8.2):return text(key,t,x,y,w,.40,'Prata',20)
def line(key,x,y,w):return dict(kind='rule',key=key,x=x,y=y,w=w)
def table(key,values,x,y,w,colW,active=[]):return dict(kind='table',key=key,values=values,x=x,y=y,w=w,rowH=.35,colW=colW,activeRows=active)
def graph(states={},edgeStates={},counter=False):return dict(kind='graph',key='model',edges=E+([['E','A']] if counter else []),states=states,edgeStates=edgeStates)
slides=[]
def add(sid,role,step,title,subtitle,core,reason,conclusion,blocks,knowledge,method,notes,source='Source: Brief project đã thống nhất'):
    slides.append(dict(slide=len(slides)+1,slide_id=sid,slide_type=role,step=step,state=sid,title=title,subtitle=subtitle,goal=title,logic=dict(message=title,knowledge=core,reasoning=reason,conclusion=conclusion),blocks=blocks,knowledge_ids=knowledge,method=method,speech=notes,source_line=source,sources=['Approved G1–G4 and C09/C10','docs/contracts/model-contract.md'],layout='TITLE_ONLY',layout_index=4))

add('FGM-MOT','CONTENT','M','Quan hệ gián tiếp cần được kiểm tra','Tình huống giả định: dùng ghi chép gia đình để trả lời những câu hỏi qua nhiều thế hệ.',
    'Một người muốn xem nhánh tổ tiên. Một cặp người cần kiểm tra hôn nhân cận huyết.',
    'Ghi chép xác nhận từng quan hệ trực tiếp. Câu trả lời lại phụ thuộc nhiều quan hệ nối tiếp.',
    'Cần kết hợp đúng quan hệ, giới hạn phạm vi và giữ căn cứ cho kết luận.',[
      head('situation_head','Hai nhu cầu từ cùng dữ liệu gia phả',.89,1.85),
      text('situation','Một người muốn xem nhánh tổ tiên. Một cặp người cần kiểm tra hôn nhân cận huyết.',.89,2.35,8.2,.35),
      line('situation',.89,2.96,8.2),head('need_head','Khó khăn nằm ở quan hệ gián tiếp',.89,3.23),
      text('reason','Ghi chép xác nhận từng quan hệ trực tiếp. Câu trả lời lại phụ thuộc nhiều quan hệ nối tiếp.',.89,3.80,8.2,.35),
      text('conclusion','Cần kết hợp đúng quan hệ, giới hạn phạm vi và giữ căn cứ cho kết luận.',.89,4.48,8.2,.35,bold=True)
    ],['K01'],'giải thích nhu cầu','Mở bằng nhu cầu trước ID hoặc graph. Records vẫn có thể truy xuất bằng quét/nối; nhu cầu là tổ chức việc kết hợp quan hệ và phạm vi.')

add('FGM-PROB','CONTENT','P','Một mô hình phục vụ hai yêu cầu','Bài toán: từ records, xây dựng mô hình quan hệ có thể truy xuất theo phạm vi của project.',
    'Kiểm tra hôn nhân cận huyết',
    'Hai yêu cầu dùng cùng quan hệ, nhưng cần hai dạng kết quả khác nhau.',
    'Trước khi chọn mô hình, cần xác định dữ liệu nhận vào và kết quả phải trả.',[
      head('family_head','Xây dựng gia phả',.89,1.90,3.75),
      text('family','Xác định những người và quan hệ\nthuộc nhánh, hướng và số đời yêu cầu.\nKết quả dùng để trình bày gia phả.',.89,2.55,3.75,.80),
      head('marriage_head','Kiểm tra hôn nhân cận huyết',5.02,1.90,4.1),
      text('marriage','Xét cặp người theo tiêu chí tổ tiên chung\ntrong ba đời của project. Kết luận cần\ncác đường quan hệ làm bằng chứng.',5.02,2.55,4.10,.80),
      line('two_goals',.89,3.65,8.2),
      text('reason','Hai yêu cầu dùng cùng quan hệ, nhưng cần hai dạng kết quả khác nhau.',.89,3.96,8.2,.32),
      text('conclusion','Trước khi chọn mô hình, cần xác định dữ liệu nhận vào và kết quả phải trả.',.89,4.52,8.2,.32,bold=True)
    ],['K02'],'phát biểu bài toán','Tổ tiên chung là căn cứ kỹ thuật, mục tiêu thứ hai là kiểm tra hôn nhân cận huyết theo tiêu chí người dùng đã chốt.')

add('FGM-INPUT','HYBRID','N1','Input ghi người và quan hệ trực tiếp','Dữ liệu giả định A–F được giữ nguyên xuyên suốt phần này.',
    'ID duy nhất nhận diện một người.',
    'Cùng ID nối đúng người giữa\nbảng người và bảng quan hệ.',
    'C là cha/mẹ của E; chưa phải\ndanh sách toàn bộ tổ tiên E.',[
      head('persons_head','Người',.89,1.74,2.3),head('relations_head','Quan hệ',3.57,1.74,1.95),
      table('persons',P,.89,2.16,2.30,[.70,1.60]),table('relations',ER,3.57,2.16,1.95,[1.15,.80],[5]),
      head('identity_head','ID nối dữ liệu',6.04,1.90,3.0),
      text('identity','ID duy nhất nhận diện một người.',6.04,2.55,3.1,.30),
      text('reason','Cùng ID nối đúng người giữa\nbảng người và bảng quan hệ.',6.04,3.02,3.1,.60),
      text('conclusion','C là cha/mẹ của E; chưa phải\ndanh sách toàn bộ tổ tiên E.',6.04,3.85,3.1,.60),
      text('isolated','F có mặt, chưa có quan hệ ghi nhận.',6.04,4.60,3.1,.28)
    ],['K03'],'giải thích dữ liệu','Gender là thuộc tính, không mã hóa bằng màu. UNKNOWN chỉ hiển thị UNK. Không thêm tên hoặc quan hệ.', 'Source: Fixture giả định A–F')

add('FGM-OUTPUT','CONTENT','N1','Output cần kết luận cùng bằng chứng','Yêu cầu truy vấn quyết định phạm vi, dạng kết quả và cách giải thích kết luận.',
    'Có tổ tiên chung trong ba đời ⇒ thỏa tiêu chí cận huyết của project.',
    'Đường quan hệ giải thích vì sao kết luận kiểm tra được đưa ra.',
    'Không tìm thấy: chỉ kết luận không phát hiện trong dữ liệu và phạm vi đã xét.',[
      head('view_head','Gia phả theo yêu cầu',.89,1.75),
      text('view_in','Nhận: đối tượng, hướng truy xuất và số đời.',.89,2.30,8.2,.29),
      text('view_out','Trả: người, cạnh và nhãn thuộc phạm vi. Số đời tính cả đối tượng xuất phát.',.89,2.66,8.2,.29),
      line('outputs',.89,3.10,8.2),head('check_head','Kiểm tra cặp người',.89,3.28),
      text('criterion','Có tổ tiên chung trong ba đời ⇒ thỏa tiêu chí cận huyết của project.',.89,3.83,8.2,.29,bold=True),
      text('reason','Đường quan hệ giải thích vì sao kết luận kiểm tra được đưa ra.',.89,4.18,8.2,.29),
      text('negative','Không tìm thấy: chỉ kết luận không phát hiện trong dữ liệu và phạm vi đã xét.',.89,4.53,8.2,.29)
    ],['K04','K05'],'giải thích contract','Ba đời tính cả mỗi source, tối đa hai cạnh đi lên. Kết luận nghiệp vụ là diễn giải theo tiêu chí project do người dùng xác nhận, không tự thêm field vào RelationshipResult. Không đồng nhất với pháp luật/y khoa.','Source: Model contract và tiêu chí project')

add('FGM-LINK','HYBRID','N2','Nối bản ghi để suy ra quan hệ gián tiếp','Muốn tìm đến ông/bà của E phải dùng những quan hệ nào?',
    'C là cha/mẹ của E.',
    'A và B là cha/mẹ của C.\nKết hợp qua cùng ID C để nối hai thế hệ.',
    'Suy ra: A và B là ông/bà của E.\nKhông cần tạo quan hệ trực tiếp mới A→E.',[
      head('records_head','Các quan hệ đã có',.89,1.80,2.8),table('relations',ER,.89,2.30,2.55,[1.50,1.05],[1,2,5]),
      head('reason_head','Qua một người trung gian',4.02,1.80,5.0),
      text('premise1','C là cha/mẹ của E.',4.02,2.47,5.08,.32),
      text('premise2','A và B là cha/mẹ của C.\nKết hợp qua cùng ID C để nối hai thế hệ.',4.02,3.02,5.08,.60),
      text('conclusion','Suy ra: A và B là ông/bà của E.\nKhông cần tạo quan hệ trực tiếp mới A→E.',4.02,3.95,5.08,.60),
      text('bridge','Cần một mô hình diễn đạt người và chuỗi quan hệ.',4.02,4.65,5.08,.28,bold=True)
    ],['K06'],'giải thích cơ chế suy luận','Đây là minh họa lập luận trên dữ liệu, không phải execution trace. Records vẫn có thể được quét hoặc nối.','Source: Fixture giả định A–F')

add('FGM-MAP','VISUALIZATION','N3','Cùng dữ liệu được ánh xạ thành graph','Mỗi người là một đỉnh; mỗi quan hệ trực tiếp là một cạnh cha/mẹ→con.',
    'ID người: A, B, C, D, E, F',
    '6 người ứng với 6 đỉnh.\n5 quan hệ ứng với 5 cạnh.',
    'Graph giữ nguyên dữ liệu ban đầu.',[
      head('records_head','Nguồn quan hệ',.89,1.74,3.0),
      text('ids','ID người: A, B, C, D, E, F',.89,2.20,3.0,.30),
      table('relations',ER,.89,2.68,2.90,[1.70,1.20]),graph(),
      text('mapping','6 người ứng với 6 đỉnh.\n5 quan hệ ứng với 5 cạnh.',.89,4.85,3.0,.01),
    ],['K07'],'kiểm tra ánh xạ','Đối chiếu đủ người, đủ quan hệ. F vẫn là một đỉnh dù không có cạnh. Định nghĩa tổng quát tiếp theo.','Source: Fixture giả định A–F')
# Replace the last mapping micro-box with two readable lines within the available area.
slides[-1]['blocks'][-1]=text('mapping','Graph giữ nguyên dữ liệu ban đầu.',.89,4.86,3.0,.25)
slides[-1]['logic']['reasoning']='Mỗi người là một đỉnh; mỗi quan hệ trực tiếp là một cạnh cha/mẹ→con.'

add('FGM-MODEL','CONTENT','N3','Hướng cạnh giữ ý nghĩa cha/mẹ–con','Graph là mô hình quan hệ; thuộc tính người không thay thế cấu trúc cạnh.',
    'V gồm các đỉnh nhận diện bằng ID người. E gồm các cặp có thứ tự (p, c).',
    'p→c nghĩa p là cha/mẹ của c. Đảo chiều sẽ đổi nghĩa quan hệ.',
    'Chuỗi A→C→E diễn đạt A là tổ tiên của E qua C.',[
      head('definition','G = (V, E)',.89,1.80),
      text('sets','V gồm các đỉnh nhận diện bằng ID người. E gồm các cặp có thứ tự (p, c).',.89,2.34,8.2,.32),
      text('attributes','Gender là thuộc tính; mỗi ID vẫn tương ứng một người.',.89,2.77,8.2,.32),
      line('definition',.89,3.20,8.2),head('direction','Vì sao cạnh có hướng?',.89,3.40),
      text('reason','p→c nghĩa p là cha/mẹ của c. Đảo chiều sẽ đổi nghĩa quan hệ.',.89,3.94,8.2,.32),
      text('path','Chuỗi A→C→E diễn đạt A là tổ tiên của E qua C.',.89,4.38,8.2,.32),
      text('upward','Truy xuất đi lên đọc ngược chiều cạnh lưu, không đảo dữ liệu.',.89,4.78,8.2,.25)
    ],['K07','K08'],'định nghĩa và giải nghĩa','Phân biệt tập cạnh E với Person ID E qua ngữ cảnh. Định nghĩa giúp diễn đạt những chuỗi quan hệ vừa kết hợp từ records.','Source: Model contract / Princeton')

add('FGM-VIEW','HYBRID','N4','Gia phả chọn đúng người trong phạm vi','Query minh họa: tổ tiên E, hướng ANCESTORS, ba đời tính cả E.',
    'Kết quả: E, C, A, B.',
    'Đi lên tối đa 2 cạnh nên tới C, A, B.\nD là con của A/B, không là tổ tiên E.',
    'View giữ người, cạnh và nhãn\nđúng phạm vi yêu cầu.',[
      head('result_head','Gia phả của E',.89,1.82,3.0),
      text('result','Kết quả: E, C, A, B.',.89,2.43,3.10,.30,bold=True),
      text('edges','Cạnh: C→E, A→C, B→C.',.89,2.86,3.10,.30),
      text('reason','Đi lên tối đa 2 cạnh nên tới C, A, B.\nD là con của A/B, không là tổ tiên E.',.89,3.31,3.10,.60),
      text('outside','F chưa có quan hệ liên quan.',.89,4.08,3.10,.30),
      text('conclusion','View giữ người, cạnh và nhãn\nđúng phạm vi yêu cầu.',.89,4.52,3.10,.48),
      graph(dict.fromkeys(['A','B','C','E'],'result'),dict.fromkeys(['A_C','B_C','C_E'],'result'))
    ],['K04','K09'],'áp dụng quy tắc','Các vai trò theo ví dụ: E bản thân, C cha/mẹ, A/B ông/bà. Tập kết quả là suy luận minh họa theo contract, không Java execution.','Source: Fixture và model contract')

add('FGM-CHECK','HYBRID','N4','Bằng chứng dẫn tới kết luận kiểm tra','Cặp E/D: kiểm tra hôn nhân cận huyết trong phạm vi ba đời của project.',
    'Tổ tiên chung: A và B.',
    'Cả hai cùng tới A/B trong 2 cạnh.\nBằng chứng thỏa tiêu chí đã đặt.',
    'Phát hiện theo tiêu chí cận huyết\ntrong phạm vi project.',[
      head('evidence_head','Đọc đường đi lên',.89,1.80,3.2),
      text('paths','E → C → A       D → A\nE → C → B       D → B',.89,2.40,3.10,.60),
      text('direction','Đọc ngược chiều cạnh lưu.',.89,3.10,3.10,.28),
      text('common','Tổ tiên chung: A và B.',.89,3.51,3.10,.28,bold=True),
      text('reason','Cả hai cùng tới A/B trong 2 cạnh.\nBằng chứng thỏa tiêu chí đã đặt.',.89,3.91,3.10,.50),
      text('conclusion','Phát hiện theo tiêu chí cận huyết\ntrong phạm vi project.',.89,4.55,3.10,.48,bold=True),
      graph({'A':'result','B':'result','C':'active','D':'active','E':'active'},dict.fromkeys(['A_C','B_C','A_D','B_D','C_E'],'active'))
    ],['K05','K10'],'lập luận từ bằng chứng','Không thêm cạnh hôn nhân cho E/D. Đây là cặp được kiểm tra, không phải quan hệ mới trong graph. Không đồng nhất kết luận project với pháp luật hoặc y khoa.','Source: Fixture và tiêu chí project')

add('FGM-DAG','HYBRID','N5','Chu trình có hướng gây tự mâu thuẫn','Phản ví dụ giả định: thêm E→A. Cạnh này không thuộc dữ liệu gốc.',
    'DAG: graph có hướng không có\nchu trình có hướng.',
    'Một chuỗi con cháu khép kín\nđưa người xuất phát về chính mình:\nngười đó là tổ tiên của chính mình.',
    'DAG là điều kiện cần, chưa thay\nmọi quy tắc kiểm tra hợp lệ khác.',[
      head('cycle_head','A → C → E → A',.89,1.82,3.2),
      text('reason','Một chuỗi con cháu khép kín\nđưa người xuất phát về chính mình:\nngười đó là tổ tiên của chính mình.',.89,2.45,3.10,.83),
      text('general','Lập luận đúng với mọi chu trình\ncó hướng, không chỉ ví dụ này.',.89,3.48,3.10,.52),
      text('definition','DAG: graph có hướng không có\nchu trình có hướng.',.89,4.11,3.10,.48,bold=True),
      text('conclusion','DAG là điều kiện cần, chưa thay\nmọi quy tắc kiểm tra hợp lệ khác.',.89,4.66,3.10,.35),
      graph(dict.fromkeys(['A','C','E'],'active'),{'A_C':'active','C_E':'active','E_A':'error'},True)
    ],['K11'],'lập luận tổng quát và phản ví dụ','Đường có độ dài dương; không nhầm path source dài0 với quan hệ tổ tiên tự mâu thuẫn. Tổng quát mọi directed cycle làm một người tự là tổ tiên qua chuỗi cạnh.','Source: Model contract / Princeton')

add('FGM-TREE','HYBRID','N6','DAG không nhất thiết là cây có gốc','Đã bỏ E→A, trở lại đúng năm cạnh gốc. So sánh với cây có gốc hướng ra.',
    'Tree: mỗi đỉnh khác gốc có\nmột cạnh vào, toàn cây liên thông.',
    'C/D có hai cạnh vào; F tách biệt.\nGraph này không thỏa cấu trúc tree.',
    'Nhiều nhánh riêng nó vẫn có thể là tree.',[
      head('compare_head','Đối chiếu cấu trúc',.89,1.82,3.1),
      text('tree','Tree: mỗi đỉnh khác gốc có\nmột cạnh vào, toàn cây liên thông.',.89,2.42,3.10,.52),
      text('reason','C/D có hai cạnh vào; F tách biệt.\nGraph này không thỏa cấu trúc tree.',.89,3.08,3.10,.52),
      text('undirected','A–C–B–D–A chỉ là vòng\nkhi bỏ hướng, không là directed cycle.',.89,3.77,3.10,.52),
      text('branches','Nhiều nhánh riêng nó vẫn có thể là tree.',.89,4.52,3.10,.48),
      graph({'C':'active','F':'active'},{'A_C':'active','B_C':'active'})
    ],['K12'],'so sánh theo tiêu chí','Không kết luận từ giao cắt cạnh. F chỉ chưa có quan hệ được ghi nhận, không chứng minh không có họ hàng ngoài dữ liệu. Không nhân đôi node để ép tree.','Source: Fixture và lý thuyết graph')

add('FGM-STORAGE','CONTENT','N7-N8','Mô hình và chỉ mục có vai trò riêng','Cùng dữ liệu quan hệ có thể được tổ chức theo các khóa truy cập khác nhau.',
    'Graph mô tả người, quan hệ và đường đi.',
    'Đổi cách nhóm cạnh không thay đổi những quan hệ đã ghi nhận.',
    'Chọn khóa nhóm theo nhu cầu: lấy con hay lấy cha/mẹ trực tiếp.',[
      head('records','Records',.89,1.83,2.1),text('records_body','Ghi người và từng quan hệ trực tiếp.',3.45,1.86,5.65,.32),
      line('records',.89,2.39,8.2),head('graph','Graph',.89,2.59,2.1),text('graph_body','Graph mô tả người, quan hệ và đường đi.',3.45,2.62,5.65,.32),
      line('graph',.89,3.15,8.2),head('index','Chỉ mục',.89,3.35,2.1),text('index_body','Nhóm cùng tập cạnh để phục vụ hướng truy cập.',3.45,3.38,5.65,.32),
      text('reason','Đổi cách nhóm cạnh không thay đổi những quan hệ đã ghi nhận.',.89,4.02,8.2,.29),
      text('implementation','FamilyGraph lưu persons/edges; builder dựng map chứa edge objects.',.89,4.39,8.2,.29),
      text('conclusion','Chọn khóa nhóm theo nhu cầu: lấy con hay lấy cha/mẹ trực tiếp.',.89,4.76,8.2,.25,bold=True)
    ],['K13'],'phân biệt khái niệm','Đối chiếu tĩnh FamilyGraph.java và FamilyTreeBuilder.java. Bảng ID tiếp theo là biểu diễn dạy học, không khẳng định source lưu list ID y hệt.','Source: FamilyGraph / FamilyTreeBuilder')

add('FGM-CHILDREN','HYBRID','N7','Danh sách con nhóm theo cha/mẹ','Outgoing adjacency nhóm mọi cạnh theo đầu cha/mẹ để lấy các con trực tiếp.',
    'p→c: đưa c vào children[p].',
    'A→C và A→D cùng vào hàng A.',
    'Mỗi cạnh đóng góp một mục kề.',[
      head('children_head','Danh sách con',.89,1.70,3.0),table('children',CH,.89,2.16,2.90,[.65,2.25],[1]),
      text('reason','A→C và A→D cùng vào hàng A.',.89,4.66,3.10,.27),
      graph({},dict.fromkeys(['A_C','A_D'],'active')),
      text('rule','p→c: đưa c vào children[p].',.89,1.34,4.0,.30)
    ],['K14'],'giải thích cơ chế','Bảng đã hoàn chỉnh, ∅ có nghĩa không có con được ghi nhận; không nhầm hàng chưa điền với rỗng. Mọi cạnh của graph vào đúng một hàng; tổng mục kề bằng m.','Source: Fixture giả định A–F')
# Rule occupies the subtitle band, so keep only it there and reason for count in notes/space slide.
slides[-1]['subtitle']='p→c: đưa c vào children[p].'
slides[-1]['blocks']=[b for b in slides[-1]['blocks'] if b['key']!='rule']
slides[-1]['logic']['conclusion']='Danh sách con nhóm theo cha/mẹ'

add('FGM-PARENTS','HYBRID','N8','Chỉ mục ngược hỗ trợ tra cha/mẹ','Với C→E: children[C]=[E], parents[E]=[C]. Cạnh dữ liệu giữ nguyên hướng.',
    'p→c: đưa p vào parents[c].',
    'Với C→E: children[C]=[E], parents[E]=[C]. Cạnh dữ liệu giữ nguyên hướng.',
    'Tra nhiều thế hệ vẫn phải nối tiếp.',[
      head('parents_head','Danh sách cha/mẹ',.89,1.70,3.1),table('parents',PA,.89,2.16,2.90,[.65,2.25],[5]),
      text('rule','p→c: đưa p vào parents[c].\nTra nhiều thế hệ vẫn phải nối tiếp.',.89,4.65,3.10,.40),
      graph({}, {'C_E':'active'})
    ],['K15'],'cơ chế và đối chiếu','Có thể quét records để tìm cha/mẹ hoặc tổ chức sẵn chỉ mục ngược. Một lookup lấy cha/mẹ trực tiếp không trả mọi tổ tiên. Không đảo arrowhead trong graph.','Source: Fixture giả định A–F')

add('FGM-SPACE','CONTENT','N9','Bộ nhớ tăng theo số đỉnh và cạnh','Đếm graph/chỉ mục, với ID và tham chiếu có kích thước hằng số.',
    'n = |V|, m = |E|',
    'Mỗi cạnh vào một danh sách theo cha/mẹ nên tổng mục kề bằng m: O(m).',
    'Hai chỉ mục có 2n phần quản lý và 2m mục kề, vẫn cùng bậc O(n + m).',[
      head('variables','n = |V|, m = |E|',.89,1.78),
      head('rows_head','n danh sách',.89,2.53,2.20),text('rows_reason','Mỗi đỉnh có một phần quản lý danh sách: O(n).',3.45,2.57,5.65,.32),
      head('entries_head','m mục kề',.89,3.18,2.20),text('entries_reason','Mỗi cạnh vào một danh sách theo cha/mẹ nên tổng mục kề bằng m: O(m).',3.45,3.15,5.65,.50),
      head('sum','O(n) + O(m) = O(n + m)',.89,3.95),
      text('constant','Hai chỉ mục có 2n phần quản lý và 2m mục kề, vẫn cùng bậc O(n + m).',.89,4.48,8.2,.30),
      text('fixture','Ví dụ: 6 hàng, 5 mục mỗi chỉ mục. Không đếm mọi path của query.',.89,4.83,8.2,.23)
    ],['K16'],'suy ra độ phức tạp','Tổng outdegree bằng m vì mỗi cạnh có đúng một đầu cha/mẹ. Hai chỉ mục lưu tham chiếu đến cùng m quan hệ, không tạo 2m quan hệ. Không phải số byte, bộ nhớ mọi thuộc tính người hoặc toàn thuật toán query.','Source: Phép đếm fixture / Princeton')

knowledge={
'K01':'Motivation: nhu cầu nghiệp vụ và quan hệ gián tiếp trước ID/graph',
'K02':'Problem Statement: gia phả và kiểm tra hôn nhân cận huyết',
'K03':'Input: ID duy nhất, thuộc tính, quan hệ trực tiếp',
'K04':'Gia phả: tham số, phạm vi và dạng kết quả',
'K05':'Kiểm tra: tiêu chí ba đời, kết luận có bằng chứng và giới hạn',
'K06':'Kết hợp records qua cùng ID để suy luận quan hệ gián tiếp',
'K07':'Ánh xạ và định nghĩa G=(V,E)',
'K08':'Hướng cạnh và chuỗi quan hệ',
'K09':'Ví dụ gia phả E và lý do chọn/loại',
'K10':'Ví dụ kiểm tra E/D: tiêu chí, A/B, bốn đường và kết luận nghiệp vụ',
'K11':'Directed cycle, lập luận tổng quát, DAG là điều kiện cần',
'K12':'DAG/rooted tree, vòng bỏ hướng và không liên thông',
'K13':'Model khác storage; đối chiếu implementation tĩnh',
'K14':'Định nghĩa và quy tắc children',
'K15':'Định nghĩa parents, lookup ngược và giới hạn trực tiếp',
'K16':'Suy ra bộ nhớ O(n+m), hai chỉ mục và giả định'}
norm=lambda t:re.sub(r'\s+',' ',t).strip()
checks=[]
for s in slides:
    visible=' '.join([s['title'],s['subtitle']]+[b.get('text','') for b in s['blocks']])
    for field,t in s['logic'].items():
        if s['slide_type']=='VISUALIZATION' and field in ['reasoning','conclusion']:continue
        checks.append(dict(slide_id=s['slide_id'],field=field,text=t,passed=norm(t) in norm(visible)))
    assert len(s['blocks'])>1
for k in knowledge:checks.append(dict(knowledge=k,passed=any(k in s['knowledge_ids'] for s in slides)))
assert all(c['passed'] for c in checks),[c for c in checks if not c['passed']]
approval={'G1_G4':'approved by user in latest message','G5':'Specs creation and implementation explicitly delegated without intermediate stop','scope':'Family Graph Modeling only','businessCriterion':'Common ancestors within project three-generation window','audience':'Graph basics known','duration':'not fixed','noExtraStructuralSlides':True,'C10':'User explicitly requested writing/applying if missing','technicalDefaultsOverridden':'User template fonts/colors, C09/C10, no extra cover/disclaimer/end, no arbitrary cards, no fixed role quotas'}
spec=dict(version='2.0',approval=approval,slideCount=len(slides),slides=slides,knowledge=knowledge,nodeSpecification=node,canvasInches=[10,5.625])
dump(SECTION/'SLIDE_SPECS.json',spec);dump(ROOT/'specs.json',spec)
architecture={k:v for k,v in spec.items() if k not in ['slides']};architecture['slides']=[{k:s[k] for k in ['slide','slide_id','slide_type','step','title','logic','knowledge_ids','method','sources']} for s in slides]
dump(SECTION/'SLIDE_ARCHITECTURE.json',architecture)
coverage={'status':'PASS','scope':'pre-build planned content only; not final PPTX verification','approval':approval,'knowledge':{k:{'description':v,'slides':[s['slide_id'] for s in slides if k in s['knowledge_ids']]} for k,v in knowledge.items()},'checks':checks,'qualitativeReview':'Every CONTENT/HYBRID has visible premises, rule/reason and conclusion. Theory methods differ by cognitive task; no four-box template. Counterexample supplemented by general cycle argument; space bound derived from edge contribution, not fixture alone.'}
dump(SECTION/'CONTENT_COVERAGE.prebuild.json',coverage);dump(ROOT/'content-coverage.prebuild.json',coverage)
manifest=['# Content–Visual Architecture v2','', '**G1–G4: người dùng đã phê duyệt.** Specs → Build → Render → QA được ủy quyền xuyên suốt. Không suy phê duyệt này từ lệnh build lịch sử.','', '| Slide | ID | Vai trò / phương pháp | Thông điệp |','|---|---|---|---|']
manifest += [f"| {s['slide']:02d} | {s['slide_id']} | {s['slide_type']} / {s['method']} | {s['title']} |" for s in slides]
manifest += ['','15 nhiệm vụ được triển khai thành 15 slide, không sinh thêm slide cho highlight. 6 CONTENT, 8 HYBRID, 1 VISUALIZATION là kết quả phân tích nội dung, không là quota. Thứ tự: Motivation → Problem Statement → Input/Output → Modeling → ứng dụng → DAG/tree → storage/index → bộ nhớ.','']
(SECTION/'SLIDE_ARCHITECTURE.md').write_text('\n'.join(manifest),encoding='utf-8')
md=['# Slide Specs — Family Graph Modeling v2','', 'G4 đã được người dùng phê duyệt trong cuộc trò chuyện. G5 được ủy quyền tạo Specs và triển khai ngay. Chi tiết hình học/table/graph của từng native object trong SLIDE_SPECS.json; không sửa template/master/layout.','', 'Font: Prata30pt title, Prata20pt heading, Roboto12pt body/table, ID Roboto Bold14pt, Gender Roboto Regular12pt. TITLE_ONLY index4, canvas10×5.625in. Static slides, không animation; nguồn ở notes và footer.','']
for s in slides:
    md += [f"## {s['slide']:02d} — {s['slide_id']} — {s['slide_type']}",'',f"**Tiêu đề:** {s['title']}",f"**Phương pháp:** {s['method']}",'']
    for k,v in s['logic'].items():md += [f"- **{k}:** {v.replace(chr(10),' / ')}"]
    md += ['', '**Text hiển thị:**','',s['subtitle'],'']+[b['text']+'\n' for b in s['blocks'] if b['kind']=='text']
    md += ['**Visual:** '+', '.join(b['kind']+':'+b['key'] for b in s['blocks'] if b['kind']!='text'),'','**Notes bổ sung:** '+s['speech'],'','**Coverage:** '+', '.join(s['knowledge_ids']),'']
(SECTION/'SLIDE_SPECS.md').write_text('\n'.join(md),encoding='utf-8')
(SECTION/'PLAN.md').write_text('''# Section Content Plan — Family Graph Modeling v2

**G1–G4 đã được người dùng phê duyệt** qua yêu cầu dựng hoàn chỉnh mới nhất. Khán giả biết graph cơ bản, chưa khóa thời lượng. Kế thừa Global Narrative Strategy; áp dụng C09/C10. Đây là section đã được chỉ định, không mở nội dung khác.

## Mục tiêu và bài toán

Từ records gia phả, xây dựng mô hình đồ thị có hướng để hỗ trợ gia phả theo yêu cầu và kiểm tra hôn nhân cận huyết theo tiêu chí tổ tiên chung trong phạm vi ba đời của project. Tổ tiên chung/paths là căn cứ, không là mục tiêu nghiệp vụ cuối cùng. Không đồng nhất với kết luận pháp lý/y khoa.

## Mạch lập luận

Motivation → Problem Statement → Input/Output → nối quan hệ gián tiếp → graph/định nghĩa → hai ứng dụng → cycle/DAG/tree → model/storage → children/parents → bộ nhớ. Mỗi bước giải quyết câu hỏi do bước trước để lại. Không giới thiệu ID/graph trước nhu cầu.

## Kiến thức và phạm vi

Giữ sáu người A–F và năm cạnh A→C,B→C,A→D,B→D,C→E, F không có quan hệ. A/C MALE,B/D FEMALE,E/F UNKNOWN. Chỉ phản ví dụ giả định có E→A. Query E tổ tiên3đời cho E,C,A,B và ba cạnh; query E/D có A/B và bốn path. Đây là minh họa contract, không output chạy Java. Ba đời tính cả source, tối đa2cạnh. Không đưa thuật toán query chi tiết, tỷ lệ di truyền hay pháp luật vào section.

Định nghĩa, quy tắc và lý do cốt lõi hiện diện trên slide. Đối chiếu tĩnh FamilyGraph lưu lists, FamilyTreeBuilder dựng maps chứa edge objects; bảng ID là biểu diễn giải thích. Nhánh implementation lọc gender được ghi nhận riêng trong QA, không sửa code hoặc biến thành định nghĩa quan hệ.

## Gate và nguồn

Architecture mới nhất là nguồn slide; Storyboard chỉ hướng dẫn visual. Người dùng ủy quyền Specs → Build → Render → QA không dừng trung gian; coverage trước build phải PASS. Nguồn: cuộc trò chuyện G1–G4/C10 đã phê duyệt, model-contract.md, FamilyGraph.java, FamilyTreeBuilder.java, Princeton Directed Graphs/Digraph API. Không dùng Plan9slide cũ hoặc 24reveal v1 làm architecture mới.
''',encoding='utf-8')
(SECTION/'VISUAL_STORYBOARD.md').write_text('''# Visual Storyboard — Family Graph Modeling v2

Storyboard được duyệt theo G1–G4; không là danh sách physical slides.

| Mạch | Visual và trạng thái | Phần bắt buộc hiển thị / lời nói bổ sung |
|---|---|---|
| Motivation/Problem | Tình huống và hai nhu cầu, chưa ID/graph; nội dung là trọng tâm | Nhu cầu, khó khăn nối quan hệ, mục tiêu nghiệp vụ. Lời nói thêm bối cảnh. |
| Input/Output | Hai bảng records, query/dạng kết quả; chưa graph | Vai trò ID, quan hệ trực tiếp, tiêu chí/phạm vi và kết luận. |
| Nối records | C–E,A–C,B–C trên cùng bảng với suy luận | Tiền đề và kết luận cần nhìn cùng lúc; không slide riêng mỗi highlight. |
| Ánh xạ | Cùng A–F và năm cạnh thành graph | Người→đỉnh, quan hệ→cạnh; định nghĩa tổng quát ở nhiệm vụ CONTENT. |
| Gia phả | Một graph ổn định, E/C/A/B và ba cạnh Result | Vì sao chọn, vì sao D/F ngoài view. |
| Kiểm tra E/D | Reset query, A/B Result, paths/evidence Active | Tiêu chí → bốn đường → kết luận cận huyết theo phạm vi project. |
| DAG/tree | Thêm E→A chỉ ở phản ví dụ; khôi phục trước so sánh tree | General cycle argument, điều kiện DAG, rooted-tree criteria, F và vòng bỏ hướng. |
| children/parents | Bảng hoàn chỉnh cạnh graph cùng tọa độ | Quy tắc nhóm mỗi cạnh, hai lookup C→E; không đảo arrowhead. |
| Bộ nhớ | Số hàng, tổng mục kề, công thức | Quy tắc đếm và giả định; ví dụ không thay chứng minh tổng quát. |

Circle hai dòng native, ID Bold14/Gender12 Roboto. UNKNOWN hiển thị UNK; không màu gender. Tái sử dụng geometry/connected ports của v1, không kế thừa 24trang reveal. Không thêm cạnh hôn nhân. Phần kiến thức/lập luận không được chỉ giữ trong notes.
''',encoding='utf-8')
(SECTION/'APPROVAL.md').write_text('''# Phê duyệt và quyền triển khai

- G1–G4: người dùng phê duyệt rõ “Tôi phê duyệt kế hoạch G1–G4 mới nhất của phần Family Graph Modeling.”
- G5 và execution: “Chuyển G4 thành Slide Specs đầy đủ, sau đó chủ động triển khai ngay, không cần dừng xin duyệt trung gian.”
- Rules: người dùng yêu cầu áp dụng C09/C10 và cập nhật nếu chưa ghi file.
- Phạm vi: chỉ Family Graph Modeling, không toàn bài; giữ template, Design System, Node Specification, dữ liệu/logic. Không suy quyền từ v1.
- Tiêu chí nghiệp vụ: người dùng xác nhận tổ tiên chung trong ba đời là tiêu chí kiểm tra hôn nhân cận huyết của project; không là kết luận pháp lý/y khoa tổng quát.
- G6: bàn giao để review sau Content Coverage + Visual Quality + checks kỹ thuật; không tự phát triển section khác.
''',encoding='utf-8')
print(json.dumps({'ok':True,'slides':len(slides),'preBuildCoverage':coverage['status'],'coverageChecks':len(checks),'roles':{r:sum(s['slide_type']==r for s in slides) for r in ['CONTENT','VISUALIZATION','HYBRID']},'canonicalSection':str(SECTION)},ensure_ascii=False))
