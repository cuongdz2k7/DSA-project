from pathlib import Path
import json
root=Path(__file__).resolve().parent.parent
load=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
dump=lambda p,d:p.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
spec=load(root/'specs.json');manifest=load(root/'technical-typography-manifest.json')
def text(key,t,x,y,w,h,font='Roboto',size=12,bold=False):return dict(kind='text',key=key,text=t,x=x,y=y,w=w,h=h,font=font,size=size,bold=bold)
def eq(key,t,latex,x,y,w,h=.45,size=20):
 b=text(key,t,x,y,w,h,'Cambria Math',size);b['technical_segments']=[{'type':'MATH','text':t,'latex':latex}];return b
def head(key,t,x,y,w):return text(key,t,x,y,w,.40,'Prata',20)
b7=[head('model_head','Mô hình đồ thị',.89,1.83,3.9),eq('model_equation','G = (V, E)','G=(V,E)',.89,2.40,3.8),
 eq('vertex_symbol','V','V',.89,3.05,.45),text('vertex_definition','Tập đỉnh: mỗi người là một đỉnh,\nnhận diện bằng ID duy nhất.',1.55,3.05,3.3,.52),
 eq('edge_symbol','E','E',.89,3.78,.45),text('edge_definition','Tập cạnh ghi những cặp có thứ tự.',1.55,3.78,3.3,.30),
 eq('edge_pair','(p, c)','(p,c)',1.55,4.14,1.05,.40),text('edge_pair_meaning','cha/mẹ trước, con sau',2.72,4.19,2.22,.30),
 text('gender_attribute','Gender là thuộc tính của người.',.89,4.75,4.1,.28),
 head('direction_head','Ý nghĩa hướng cạnh',5.4,1.83,3.8),eq('direction_equation','p → c',r'p\to c',5.4,2.40,3.65),
 text('direction_reason','Cha/mẹ ở đầu cạnh; con ở cuối.\nĐảo chiều sẽ đổi nghĩa quan hệ.',5.4,3.03,3.7,.52),
 eq('path_equation','A → C → E',r'\mathrm{A}\to\mathrm{C}\to\mathrm{E}',5.4,3.78,3.65),
 text('path_conclusion','A là tổ tiên của E qua C.',5.4,4.32,3.7,.30),
 text('upward_conclusion','Đi lên đọc ngược chiều cạnh lưu;\nkhông đảo dữ liệu.',5.4,4.70,3.7,.40)]
b15=[eq('definitions','n = |V|, m = |E|',r'n=\lvert V\rvert,\quad m=\lvert E\rvert',.89,1.85,4.65),
 text('assumptions','Ví dụ: 6 đỉnh, 5 cạnh.\nID/tham chiếu có kích thước\nhằng số.',6.00,1.77,3.10,.61),
 head('rows_heading','Quản lý danh sách',.89,2.60,3.0),text('rows_explanation','Mỗi đỉnh có một phần\nquản lý danh sách.',4.10,2.57,3.15,.54),eq('rows_cost','O(n)',r'\mathcal{O}(n)',7.65,2.57,1.45),
 head('entries_heading','Lưu các mục kề',.89,3.32,3.0),text('entries_explanation','Mỗi cạnh góp đúng một mục;\ntổng mục kề bằng số cạnh.',4.10,3.29,3.15,.54),eq('entries_cost','O(m)',r'\mathcal{O}(m)',7.65,3.29,1.45),
 eq('sum','O(n) + O(m) = O(n + m)',r'\mathcal{O}(n)+\mathcal{O}(m)=\mathcal{O}(n+m)',.89,4.10,8.2),
 text('constant_explanation','Hai chỉ mục chỉ làm tăng hằng số:',.89,4.73,3.9,.28),eq('constant_equation','O(2n + 2m) = O(n + m)',r'\mathcal{O}(2n+2m)=\mathcal{O}(n+m)',5.10,4.61,4.0,.42)]
remove=[]
for number,blocks in [(7,b7),(15,b15)]:
 old=[o for o in manifest['objects'] if o['slide']==number and o['kind']=='shape' and '_body_' in o['name'] and not o['name'].endswith(('body_source','body_page'))]
 remove.extend({'slide':number,'name':o['name']} for o in old)
 remove.extend({'slide':number,'name':'s'+str(number)+'_rule_'+b['key']} for b in spec['slides'][number-1]['blocks'] if b['kind']=='rule')
 manifest['objects']=[o for o in manifest['objects'] if o not in old]
 s=spec['slides'][number-1];s['blocks']=blocks
 if number==7:s['subtitle']='Mỗi người là một đỉnh; quan hệ trực tiếp được lưu theo chiều từ cha/mẹ đến con.'
 else:s['subtitle']='Chỉ tính cấu trúc graph/chỉ mục; không đếm mọi path của query.'
 blocks.insert(0,text('prompt',s['subtitle'],.89,1.31,8.25,.31))
 for b in blocks:
  segments=b.get('technical_segments',[{'type':'PROSE','text':b['text']}]);b['technical_segments']=segments
  manifest['objects'].append(dict(slide=number,name=f's{number:02}_body_'+b['key'],kind='shape',text=b['text'],segments=segments,role='TEMPLATE_SUBHEADING' if b['font']=='Prata' else 'MATH_DISPLAY' if b['font']=='Cambria Math' else 'BODY',change=True,new=True,layoutReplacement=True))
manifest['layoutReplacementRemovals']=remove
manifest['presentationRevision']='Slides7/15 reflowed into aligned definition/reasoning rows, full prose sentences and independent equations; no inline math splitting on these slides. Same knowledge, no new query logic.'
spec['version']='2.2-technical-layout';dump(root/'specs.json',spec);dump(root/'technical-typography-manifest.json',manifest)
print('Reflowed theoretical slides7/15; native equations separated from prose')
