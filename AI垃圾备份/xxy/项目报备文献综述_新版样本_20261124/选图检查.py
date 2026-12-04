from pathlib import Path
from docx import Document
import pypdfium2 as pdf,re,json
w=Path(__file__).parent; root=w.parents[1]; old=w.parent/'项目报备文献综述_20261124'
d=Document(r'D:\应用数据\QQ\2_文献综述_魏征_面向宇航电源应用的紫外脉冲激光辐照实验技术.docx')
a=''.join(p.text for p in d.paragraphs[4:78]); print('samplebody',len(re.sub(r'\s','',a)),len(re.findall('[\u4e00-\u9fff]',a)))
for i in [4,7,8,9,15,78,79]:
 p=d.paragraphs[i]; print('style',i,'font',[(r.font.name,r.font.size.pt if r.font.size else None,r.bold,r._element.xpath('./w:rPr/w:rFonts/@w:eastAsia')) for r in p.runs][:4], 'spacing',p._element.xpath('./w:pPr/w:spacing/@w:line'),p._element.xpath('./w:pPr/w:spacing/@w:lineRule'),'ind',p._element.xpath('./w:pPr/w:ind/@w:firstLine'))
items={
 'cochl':next(root.rglob('P06_CochlEEG*.pdf')),
 'beats':next(root.rglob('P04_BEATS*.pdf')),
 'lhe':root/'EEG系统实现方案/A Solution for EEG Acquisition Device Based on ESP32-S3 and LH7909.pdf',
 'compare':root/'EEG系统实现方案/对比ADS1299和LHE7909论文——南京大学.pdf',
 'electrode':next(root.rglob('CIN2010-630649.pdf')),
 'ads':root/'文献调研/电源模块资料/01_TI_ADS1299数据手册.pdf',
 'ground':root/'文献调研/电源模块资料/02_ADI_MT-031混合信号接地.pdf'}
for k,p in list(items.items()):
 if not p.exists():
  print('MISSING',p);continue
 doc=pdf.PdfDocument(str(p)); print('\nSOURCE',k,p,'pages',len(doc))
 out=w/k;out.mkdir(exist_ok=True)
 for i,page in enumerate(doc):
  text=page.get_textpage().get_text_range()
  if len(doc)<15 or i<2:
   print(' PAGE',i+1,' '.join(re.findall(r'(?:Fig(?:ure)?\.?\s*\d+[^\r\n]{0,220})',text))[:800])
   page.render(scale=1.3).to_pil().save(out/f'page-{i+1}.png')
 (out/'fulltext.txt').write_text('\n\n'.join(f'PAGE {i+1}\n'+pg.get_textpage().get_text_range() for i,pg in enumerate(doc)),encoding='utf-8')
