from pathlib import Path
import pypdfium2 as P
from PIL import Image,ImageDraw
import json,re
w=Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创\GPT中间产物\项目报备文献综述_20261124');rd=w/'排版核验';rd.mkdir(exist_ok=True)
pdf=P.PdfDocument(str(w/'文献综述_排版预览.pdf'));pageinfo=[];thumbs=[]
for i in range(len(pdf)):
 page=pdf[i];im=page.render(scale=1.65).to_pil().convert('RGB');im.save(rd/f'page-{i+1}.png')
 text=page.get_textpage().get_text_range();(rd/f'page-{i+1}.txt').write_text(text,encoding='utf-8')
 pageinfo.append({'page':i+1,'chars':len(text),'start':text[:150],'end':text[-170:]})
 print('PAGE',i+1,'CHARS',len(text),'START',text[:130].replace('\r\n',' '),'END',text[-170:].replace('\r\n',' '))
 small=im.copy();small.thumbnail((370,525));c=Image.new('RGB',(400,560),'#dddddd');c.paste(small,((400-small.width)//2,25));ImageDraw.Draw(c).text((10,5),str(i+1),fill='black');thumbs.append(c)
contact=Image.new('RGB',(800,1120),'white')
for i,im in enumerate(thumbs):contact.paste(im,((i%2)*400,(i//2)*560))
contact.save(rd/'contact-sheet.png')
(w/'逐页排版信息.json').write_text(json.dumps(pageinfo,ensure_ascii=False,indent=2),encoding='utf-8')
# Locate substantive official policy phrases in archived source.
from lxml import html
r=w.parents[1];raw=(r/'GPT中间产物/文献调研_20261122/来源快照/P02_国家脑机接口产业意见.html').read_text(encoding='utf-8');t=html.fromstring(raw).text_content()
for k in ['采集','噪声','试验']:
 for m in list(re.finditer(k,t))[:2]:print('POLICY',t[max(0,m.start()-60):m.start()+100])
