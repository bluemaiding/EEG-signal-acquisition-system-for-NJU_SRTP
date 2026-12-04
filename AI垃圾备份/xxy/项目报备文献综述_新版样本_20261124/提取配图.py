from pathlib import Path
import pypdfium2 as pdf,json
w=Path(__file__).parent;root=w.parents[1];out=w/'图片';out.mkdir(exist_ok=True)
specs=[
('01_电极与皮肤等效电路','文献调研/静电防护/CIN2010-630649.pdf',2,(.085,.088,.900,.272)),
('02_ADS1299功能框图','文献调研/电源模块资料/04_TI_ADS1299数据手册.pdf',19,(.080,.122,.920,.869)),
('03_CochlEEG硬件结构','文献调研/政策+ADS1299复现/ADS1299实现论文/P06_CochlEEG_可穿戴脑电系统与基准验证_2019.pdf',4,(.070,.080,.493,.633)),
('04_BEATS系统架构','文献调研/政策+ADS1299复现/ADS1299实现论文/P04_BEATS_32通道ADS1299完整系统_开放稿.pdf',2,(.140,.068,.866,.373)),
('05_LH7909采集系统','EEG系统实现方案/A Solution for EEG Acquisition Device Based on ESP32-S3 and LH7909.pdf',2,(.270,.103,.728,.283)),
('06_两种前端P300实验','EEG系统实现方案/对比ADS1299和LHE7909论文——南京大学.pdf',3,(.135,.105,.870,.336)),
('07_数字回流耦合','文献调研/电源模块资料/02_ADI_MT-031混合信号接地.pdf',3,(.263,.098,.849,.440)),
('08_输入保护钳位结构','文献调研/静电防护/zhcafm2.pdf',5,(.294,.301,.697,.579)),
]
rows=[]
for name,path,pn,box in specs:
 doc=pdf.PdfDocument(str(root/path));im=doc[pn-1].render(scale=4).to_pil().convert('RGB');bw,bh=im.size;im=im.crop(tuple(int(v*(bw if i%2==0 else bh)) for i,v in enumerate(box)));im.save(out/(name+'.png'))
 rows.append({'file':name+'.png','source':path,'pdf_page':pn,'crop_fraction':box,'pixels':im.size})
(w/'图片来源清单.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8');print(rows)
