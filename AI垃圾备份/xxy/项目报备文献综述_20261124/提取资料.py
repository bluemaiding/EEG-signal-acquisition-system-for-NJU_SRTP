from pathlib import Path
from docx import Document
from lxml import html
import json
root=Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创')
work=root/'GPT中间产物/项目报备文献综述_20261124'
files=[]
for f in (root/'文献调研').rglob('*'):
 if f.is_file(): files.append({'file':str(f.relative_to(root/'文献调研')),'bytes':f.stat().st_size})
(work/'文件清单.json').write_text(json.dumps(files,ensure_ascii=False,indent=2),encoding='utf-8')
print('RESEARCH FILES')
for f in files: print(f['file'])
for f,name in [(Path(r'D:\Desktop\文献综述.docx'),'学校样本提取'),(root/'南京大学大学生创新训练计划申请书-脑电信号采集系统设计（修改版）.docx','修改版申请书提取')]:
 d=Document(f); lines=[]
 for p in d.paragraphs:
  if p.text.strip(): lines.append(p.text)
 for t in d.tables:
  for row in t.rows:
   lines.append(' | '.join(c.text for c in row.cells))
 (work/(name+'.txt')).write_text('\n'.join(lines),encoding='utf-8')
 if name=='学校样本提取':
  info={'sections':[],'paragraphs':[]}
  for sec in d.sections: info['sections'].append({k:getattr(sec,k).cm if getattr(sec,k) is not None else None for k in ['page_width','page_height','top_margin','bottom_margin','left_margin','right_margin']})
  for p in d.paragraphs:
   if p.text.strip(): info['paragraphs'].append({'text':p.text[:160],'style':p.style.name,'alignment':str(p.alignment),'first_indent':str(p.paragraph_format.first_line_indent),'line_spacing':str(p.paragraph_format.line_spacing),'runs':[{'text':r.text[:60],'font':r.font.name,'size':r.font.size.pt if r.font.size else None,'bold':r.bold,'east':r._element.xml if len(p.text)<30 else ''} for r in p.runs[:3]]})
  (work/'样本样式.json').write_text(json.dumps(info,ensure_ascii=False,indent=2),encoding='utf-8')
for f in (root/'文献调研').rglob('*'):
 if f.suffix.lower() in ['.md','.html'] and '政策相关' not in str(f):
  try:
   text=f.read_text(encoding='utf-8-sig')
   if f.suffix=='.html': text=html.fromstring(text).text_content()
   (work/('来源_'+f.stem+'.txt')).write_text(text,encoding='utf-8')
  except Exception as e: print('EXTRACT ERROR',f,e)
print('All text extracted to',work)
print('TEMPLATE PREVIEW')
print((work/'学校样本提取.txt').read_text(encoding='utf-8')[:12500])
