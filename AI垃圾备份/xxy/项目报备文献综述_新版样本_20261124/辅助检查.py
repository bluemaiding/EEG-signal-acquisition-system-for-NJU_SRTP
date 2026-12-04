from pathlib import Path
from docx import Document
from lxml import etree
import json,re
w=Path(__file__).parent; d=Document(r'D:\应用数据\QQ\2_文献综述_魏征_面向宇航电源应用的紫外脉冲激光辐照实验技术.docx')
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
for i in [0,1,2,3,4,5,7,8,9,15,78,79]:
 p=d.paragraphs[i]; print(i,p.text[:45], 'pPr=',etree.tostring(p._element.find('w:pPr',ns),encoding='unicode') if p._element.find('w:pPr',ns) is not None else '', 'RUNS',[(r.text[:15],r.font.name,r.font.size.pt if r.font.size else None,r.bold,r._element.xpath('./w:rPr/w:rFonts/@w:eastAsia')) for r in p.runs])
old=w.parent/'项目报备文献综述_20261124'
j=json.loads((old/'综述内容_定稿.json').read_text(encoding='utf-8')); print('REFS',json.dumps(j.get('references'),ensure_ascii=False,indent=2))
root=w.parents[1]
for p in root.rglob('*.pdf'):
 if any(k in p.name for k in ['P06_','P09_','对比ADS','A Solution','BEATS_','CIN2010','LHE7909 数据']):print('PDF',p)
