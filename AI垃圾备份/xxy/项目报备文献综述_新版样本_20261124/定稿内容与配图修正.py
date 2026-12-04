from pathlib import Path
from PIL import Image
import pypdfium2 as pdf,json
w=Path(__file__).parent;p=w/'综述正文.txt';t=p.read_text(encoding='utf-8')
t=t.replace('研究目标不宜表述为首次实现国产芯片脑电采集，因为已有文献完成了相关系统和人体实验。更合适的切入点是结合项目条件，','已有文献完成了国产前端相关系统和人体实验[10,11]。本项目结合现有条件，')
t=t.replace('其开放资料为本科项目提供了成熟基线，但使用进口AFE并不自动意味着方案不可复用，开放平台也不应被误写为硬件封闭。','其开放资料为本科项目提供了成熟基线，也为硬件修改和软件二次开发提供了条件。核心器件来源与平台开放程度是不同的评价维度。')
t=t.replace('由此可见，国内已有完整软硬件开放系统，项目的研究缺口不能笼统写成“现有研究只有电路板、没有上位机”；应具体说明本项目的器件路线、规模和验证目标与已有平台的关系。','国内已有完整软硬件开放系统，不同平台的差异主要体现于核心器件、通道规模、处理资源和验证范围。本项目的定位需结合这些差异，落实到特定器件组合下的设计与测量。')
t=t.replace('CochlEEG的研究并未止步于“能够显示波形”。','CochlEEG的研究还对实际脑电记录能力进行了评价。')
p.write_text(t,encoding='utf-8')
# Crop each electrode subfigure separately to avoid retaining one original English caption.
d=pdf.PdfDocument(str(w.parents[1]/'文献调研/静电防护/CIN2010-630649.pdf'));im=d[1].render(scale=4).to_pil().convert('RGB');bw,bh=im.size
boxes=[(.085,.088,.480,.273),(.510,.088,.900,.239)];ims=[im.crop(tuple(int(v*(bw if i%2==0 else bh)) for i,v in enumerate(box))) for box in boxes];h=max(i.height for i in ims);out=Image.new('RGB',(sum(i.width for i in ims)+80,h),'white');x=0
for a in ims:out.paste(a,(x,0));x+=a.width+80
out.save(w/'图片/01_电极与皮肤等效电路.png')
j=json.loads((w/'图片来源清单.json').read_text(encoding='utf-8'));j[0]['crop_fraction']=boxes;j[0]['arrangement']='two panels side by side';j[0]['pixels']=out.size;(w/'图片来源清单.json').write_text(json.dumps(j,ensure_ascii=False,indent=2),encoding='utf-8')
# Set accurate new-document dates instead of carrying template timestamps.
p=w/'生成修订文献综述.py';s=p.read_text(encoding='utf-8-sig');s=s.replace('from pathlib import Path','from pathlib import Path\nfrom datetime import datetime,timezone',1);s=s.replace("file=out/", "d.core_properties.created=datetime(2026,11,24,4,0,tzinfo=timezone.utc);d.core_properties.modified=datetime(2026,11,24,4,0,tzinfo=timezone.utc)\nfile=out/",1);p.write_text(s,encoding='utf-8')
