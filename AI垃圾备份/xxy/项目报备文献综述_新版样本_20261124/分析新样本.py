from docx import Document
from lxml import etree
from pathlib import Path
import zipfile,json,re,collections
p=Path(r'D:\应用数据\QQ\2_文献综述_魏征_面向宇航电源应用的紫外脉冲激光辐照实验技术.docx')
w=Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创\GPT中间产物\项目报备文献综述_新版样本_20261124')
d=Document(p)
rows=[]
for i,x in enumerate(d.paragraphs):
 f=x.paragraph_format
 rows.append({'i':i,'text':x.text,'style':x.style.name,'align':str(x.alignment),'line':str(f.line_spacing),'before':str(f.space_before),'after':str(f.space_after),'first':str(f.first_line_indent),'runs':[{'text':r.text,'font':r.font.name,'size':r.font.size.pt if r.font.size else None,'bold':r.bold,'xml':r._element.xml[:1500]} for r in x.runs]})
(w/'样本段落结构.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
(w/'样本全文.txt').write_text('\n'.join(f'{i}: {p.text}' for i,p in enumerate(d.paragraphs)),encoding='utf-8')
with zipfile.ZipFile(p) as z:
 for n in z.namelist():
  if n.startswith('word/media/'): (w/Path(n).name).write_bytes(z.read(n))
 (w/'样本styles.xml').write_bytes(z.read('word/styles.xml'))
 (w/'样本document.xml').write_bytes(z.read('word/document.xml'))
text=''.join(x.text for x in d.paragraphs)
print('chars all',len(re.sub(r'\s','',text)),'Chinese',len(re.findall(r'[\u4e00-\u9fff]',text)),'tables',len(d.tables),'images',len(d.inline_shapes))
for s in d.sections:print('section',s.page_width.mm,s.page_height.mm,'margins',s.top_margin.mm,s.bottom_margin.mm,s.left_margin.mm,s.right_margin.mm)
for row in rows:
 print(row['i'],row['style'],row['text'][:160])
print('style stats',collections.Counter((r.font.name,r.font.size.pt if r.font.size else None) for x in d.paragraphs for r in x.runs))
