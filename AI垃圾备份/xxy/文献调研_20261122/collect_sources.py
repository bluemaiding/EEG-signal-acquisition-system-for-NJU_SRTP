from pathlib import Path
import urllib.request, json, hashlib, concurrent.futures, re
from lxml import html
BASE=Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创')
WORK=BASE/'GPT中间产物'/'文献调研_20261122'; RAW=WORK/'来源快照';RAW.mkdir(exist_ok=True)
DEST=BASE/'文献调研'/'xxy'/'参考资料';DEST.mkdir(parents=True,exist_ok=True)
SOURCES=[
('P01','国家未来产业意见','https://www.miit.gov.cn/zwgk/zcwj/wjfb/yj/art/2024/art_ad15b0f08a714fd8888c0e31468b8c54.html',None),
('P02','国家脑机接口产业意见','https://www.miit.gov.cn/jgsj/kjs/wjfb/art/2025/art_438e059801414869abc50abdb06eeac6.html',None),
('P03','江苏行动方案通知','https://sst.suzhou.gov.cn/ndaservplat/Apps/psp/index.php?s=/Home/PolicySearch/policydetail/id/113201/query_value1/zone/orderway/orderway/i/3',None),
('P03A','江苏行动方案原文','https://kxjst.jiangsu.gov.cn/module/download/downfile.jsp?classid=0&filename=1ff8121d96f34465bccb2b077ed5f974.pdf','江苏省脑机接口产业创新发展行动方案_2026.pdf'),
('P04','南京行动方案通知','https://kjj.nanjing.gov.cn/njskxjswyh/202601/t20260104_5756719.html',None),
('P04A','南京行动方案原文','https://kjj.nanjing.gov.cn/njskxjswyh/202601/P020260104614924665146.docx','南京市推进脑机接口产业创新突破行动方案_宁科2025_148号.docx'),
('P05','脑机接口伦理指引','https://www.most.gov.cn/kjbgz/202402/P020250729548085721952.pdf','脑机接口研究伦理指引_2024.pdf'),
('P06','神经技术医学伦理指引','https://www.most.gov.cn/kjbgz/202507/W020250723370126988817.pdf','涉及人的神经技术医学研究伦理指引_2025.pdf'),
('T01','ADS1299数据手册','https://www.ti.com/lit/ds/symlink/ads1299.pdf','TI_ADS1299数据手册_SBAS499C.pdf'),
('T02','TI评估板用户指南','https://www.ti.com/lit/ug/slau443b/slau443b.pdf','TI_ADS1299EEG_FE用户指南_SLAU443B.pdf'),
('T03','TI评估板产品页','https://www.ti.com/tool/ADS1299EEGFE-PDK',None),
('C01','Cyton硬件规格','https://docs.openbci.com/Cyton/CytonSpecs/',None),
('C02','Cyton数据格式','https://docs.openbci.com/Cyton/CytonDataFormat/',None),
('C03','HackEEG硬件','https://github.com/starcat-io/hackeeg-shield',None),
('C04','HackEEG固件','https://github.com/starcat-io/hackeeg-driver-arduino',None),
('C05','HackEEG原理图','https://raw.githubusercontent.com/starcat-io/hackeeg-shield/master/hackeeg-shield.pdf','HackEEG原理图.pdf'),
('C06','BEATS论文','https://arxiv.org/html/2203.02102v2',None),
('C06A','BEATS论文PDF','https://arxiv.org/pdf/2203.02102','BEATS论文_2022_开放获取预印本.pdf'),
('C07','BEATS仓库','https://github.com/buptantEEG/BEATS',None),
('C08','BEATS论文书目','https://pubmed.ncbi.nlm.nih.gov/37015437/',None),
('V01','Frey对比论文','https://arxiv.org/abs/1606.02438',None),
('V01A','Frey对比论文PDF','https://arxiv.org/pdf/1606.02438','Frey_OpenBCI与医疗级设备对比_2016.pdf'),
]
OP=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def fetch(item):
 id,title,url,final=item; row=dict(id=id,title=title,url=url,date='2026-11-22')
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Referer':url.rsplit('/',1)[0]+'/'})
  with OP.open(req,timeout=30) as r: b=r.read();row.update(status=r.status,final_url=r.url,content_type=r.headers.get('Content-Type',''))
  row.update(bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
  if final:
   if final.endswith('.pdf') and not b.startswith(b'%PDF'):raise ValueError('Not PDF')
   if final.endswith('.docx') and not b.startswith(b'PK'):raise ValueError('Not DOCX')
   path=DEST/final;path.write_bytes(b)
  else:
   path=RAW/(id+'_'+title+'.html');path.write_bytes(b)
   try:
    tree=html.fromstring(b)
    for el in tree.xpath('//script|//style|//nav|//header|//footer'):el.drop_tree()
    txt='\n'.join(x.strip() for x in tree.text_content().splitlines() if x.strip())
    path.with_suffix('.txt').write_text(txt,encoding='utf-8')
    links=[{'text':a.text_content().strip(),'url':a.get('href')} for a in tree.xpath('//a[@href]') if re.search(r'pdf|sch|schematic|github|\.pcb|\.zip',a.get('href',''),re.I)]
    path.with_suffix('.links.json').write_text(json.dumps(links,ensure_ascii=False,indent=2),encoding='utf-8')
   except Exception as e:row['parse_error']=str(e)
  row['file']=str(path)
 except Exception as e:row['error']=str(e)
 return row
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
 rows=list(ex.map(fetch,SOURCES))
(WORK/'下载核验清单.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
for r in rows: print(r['id'],r.get('bytes'),r.get('error','OK'))
