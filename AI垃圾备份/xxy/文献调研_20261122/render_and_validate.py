from pathlib import Path
from zipfile import ZipFile
from lxml import etree
import pypdfium2 as P
from PIL import Image,ImageOps,ImageDraw
import re,json
W=Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创\GPT中间产物\文献调研_20261122');R=W/'排版检查';R.mkdir(exist_ok=True)
pdf=P.PdfDocument(W/'综述排版检查.pdf');thumbs=[]; info=[]
for i,page in enumerate(pdf):
 im=page.render(scale=1.45).to_pil().convert('RGB');im.save(R/f'page-{i+1:02}.png')
 t=page.get_textpage().get_text_range(); (R/f'page-{i+1:02}.txt').write_text(t,encoding='utf-8')
 print('PAGE',i+1,'chars',len(t),'start',t[30:100].replace('\r\n',' '),'end',t[-110:].replace('\r\n',' '))
 small=im.copy();small.thumbnail((300,430));canvas=Image.new('RGB',(330,470),'#dddddd');canvas.paste(small,((330-small.width)//2,25));ImageDraw.Draw(canvas).text((12,5),f'Page {i+1}',fill='black');thumbs.append(canvas)
rows=(len(thumbs)+2)//3; contact=Image.new('RGB',(990,470*rows),'white')
for i,im in enumerate(thumbs):contact.paste(im,((i%3)*330,(i//3)*470))
contact.save(R/'contact-sheet.png')
F=Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创\文献调研\xxy');d=F/'脑电采集系统政策与ADS1299成熟案例文献综述.docx'
with ZipFile(d) as z:
 bad=z.testzip(); parts=[]
 for n in z.namelist():
  if n.endswith('.xml') or n.endswith('.rels'):etree.fromstring(z.read(n));parts.append(n)
 print('ZIP_BAD',bad,'XML_PARTS',len(parts))
 root=etree.fromstring(z.read('word/document.xml'));ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
 print('TABLES',len(root.findall('.//w:tbl',ns)),'DOCX_TEXT_CHARS',len(''.join(root.itertext())))
model=json.loads((W/'report_content.json').read_text(encoding='utf-8'));refs=model['refs'];report={'pages':len(pdf),'references':len(refs),'attachments':len(list((F/'参考资料').glob('*.pdf'))),'zip_ok':bad is None,'xml_parts':len(parts),'tables':2,'attachment_existence':{r['id']:(F/'参考资料'/r['attachment']).exists() for r in refs if r['attachment']},'scope':'document structure and WPS rendering; no hardware reproduction'}
(W/'交付核验.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
