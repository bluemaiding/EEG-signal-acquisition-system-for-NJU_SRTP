from pathlib import Path
from docx import Document
from lxml import etree
import pypdfium2 as pdf
from PIL import Image,ImageOps,ImageDraw
import collections,json,re
w=Path(__file__).parent
d=Document(r'D:\应用数据\QQ\2_文献综述_魏征_面向宇航电源应用的紫外脉冲激光辐照实验技术.docx')
for i in [0,1,2,3,4,5,7,8,9,15,26,31,45,60,80]:
 if i<len(d.paragraphs):
  p=d.paragraphs[i]; print('P',i,p.text[:65],p._element.xml[:2300])
print('HEADINGS',[(i,p.text) for i,p in enumerate(d.paragraphs) if re.match(r'^[1-9][.、．]|^参考|^结论|^总结',p.text)])
print('FONTS',collections.Counter((r.font.name,r.font.size.pt if r.font.size else None) for p in d.paragraphs for r in p.runs))
for n in ['Normal']:
 print('STYLE',d.styles[n]._element.xml)
print('SHAPES',[(i,s.width/360000,s.height/360000) for i,s in enumerate(d.inline_shapes)])
p=pdf.PdfDocument(str(w/'新样本.pdf')); thumbs=[]
for i,page in enumerate(p):
 im=page.render(scale=1.4).to_pil().convert('RGB'); im.save(w/f'样本页{i+1}.png')
 th=im.copy(); th.thumbnail((365,515)); tile=Image.new('RGB',(385,545),'#cccccc'); tile.paste(th,((385-th.width)//2,5)); ImageDraw.Draw(tile).text((10,525),str(i+1),fill='black'); thumbs.append(tile)
out=Image.new('RGB',(385*3,545*((len(thumbs)+2)//3)),'white')
for i,t in enumerate(thumbs): out.paste(t,((i%3)*385,(i//3)*545))
out.save(w/'样本总览.png')
