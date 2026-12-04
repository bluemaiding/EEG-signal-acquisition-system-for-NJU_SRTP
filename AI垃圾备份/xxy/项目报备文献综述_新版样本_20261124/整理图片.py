from pathlib import Path
import re,json
from PIL import Image,ImageDraw
import pypdfium2 as pdf
w=Path(__file__).parent;t=(w/'综述正文.txt').read_text(encoding='utf-8-sig'); main='\n'.join(x for x in t.splitlines() if not x.startswith('@fig'))
print('body chars',len(re.sub(r'\s','',main)),'chinese',len(re.findall('[\u4e00-\u9fff]',main)))
p=w.parents[1]/'文献调研/政策+ADS1299复现/ADS1299实现论文/P06_CochlEEG_可穿戴脑电系统与基准验证_2019.pdf';d=pdf.PdfDocument(str(p));im=d[3].render(scale=4).to_pil().convert('RGB');bw,bh=im.size
boxes=[(.075,.084,.488,.339),(.075,.380,.488,.633)]; ims=[im.crop(tuple(int(v*(bw if i%2==0 else bh)) for i,v in enumerate(box))) for box in boxes]
h=max(x.height for x in ims);out=Image.new('RGB',(sum(x.width for x in ims)+45,h),'white');x=0
for z in ims:out.paste(z,(x,(h-z.height)//2));x+=z.width+45
out.save(w/'图片/03_CochlEEG硬件结构.png')
# revise manifest
j=json.loads((w/'图片来源清单.json').read_text(encoding='utf-8')); j[2]['crop_fraction']=boxes;j[2]['arrangement']='two panels side by side';j[2]['pixels']=out.size
(w/'图片来源清单.json').write_text(json.dumps(j,ensure_ascii=False,indent=2),encoding='utf-8')
