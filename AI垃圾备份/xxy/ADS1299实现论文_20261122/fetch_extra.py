import pathlib,urllib.request,concurrent.futures,json,hashlib,shutil
import pypdfium2 as pdfium
root=pathlib.Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创');work=root/'GPT中间产物'/'ADS1299实现论文_20261122';out=root/'文献调研'/'xxy'/'ADS1299实现论文'
jobs=[
('01_便携式多通道脑电信号采集系统_2018','https://www.ejournal.org.cn/CN/article/downloadArticleFile.do?attachType=PDF&id=9100'),
('11_Compact_EEG_EMG_STM32H7_2026','https://mdpi-res.com/d_attachment/sensors/sensors-26-01342/article_deploy/sensors-26-01342.pdf'),
('12_OpenEEG_Reconfigurable_2018','https://mdpi-res.com/d_attachment/sensors/sensors-18-02363/article_deploy/sensors-18-02363.pdf'),
('13_Wireless_8Channel_Vo_2017','https://www.lrc.quangbinhuni.edu.vn:8181/dspace/bitstream/DHQB_123456789/6210/1/A%20low-cost%20wireless%208-channel%20EEG%20acquisition%20system.pdf'),
('14_Creamino_2019_待核芯片','https://cris.unibo.it/bitstream/11585/661710/1/PP%20Creamino_A_Cost-Effective_Open-Source_EEG-Based_BCI_System.pdf'),
('15_CochlEEG_2019','https://espace2.etsmtl.ca/id/eprint/18733/1/Voix-J-2019-18733.pdf'),
('16_Mobile_SSVEP_2016','https://hal.science/hal-01311643/document')]
def fetch(j):
 name,url=j
 op=urllib.request.build_opener(urllib.request.ProxyHandler({'http':'http://127.0.0.1:7890','https':'http://127.0.0.1:7890'}))
 try:
  with op.open(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=22) as r:b=r.read();final=r.url
  if not b.startswith(b'%PDF'):raise ValueError('Not PDF '+b[:40].decode('utf8','replace'))
  p=out/(name+'.pdf');p.write_bytes(b);pdf=pdfium.PdfDocument(p)
  text='\n\n'.join('[PDF page %d]\n%s'%(i+1,pdf[i].get_textpage().get_text_range()) for i in range(len(pdf)))
  (work/(name+'.txt')).write_text(text,encoding='utf8')
  print(name,'OK',len(pdf),len(b),flush=True);return {'name':name,'url':url,'final':final,'path':str(p),'pages':len(pdf),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'status':'ok'}
 except Exception as e:print(name,'FAIL',str(e),flush=True);return {'name':name,'url':url,'status':'failed','error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:results=list(ex.map(fetch,jobs))
(work/'downloads_extra.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf8')
for name in ['BEATS论文_2022_开放获取预印本.pdf','Frey_OpenBCI与医疗级设备对比_2016.pdf']:
 shutil.copy2(root/'文献调研'/'xxy'/'参考资料'/name,out/name)
