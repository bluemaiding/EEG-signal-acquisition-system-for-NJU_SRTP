import urllib.request,concurrent.futures,pathlib,json,hashlib,time
import pypdfium2 as pdfium
root=pathlib.Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创')
work=root/'GPT中间产物'/'ADS1299实现论文_20261122'
out=root/'文献调研'/'xxy'/'ADS1299实现论文'; out.mkdir(parents=True,exist_ok=True)
jobs=[
('01_便携式多通道脑电信号采集系统_2018','https://www.ejournal.org.cn/CN/article/downloadArticleFile.do?attachType=PDF&id=10549'),
('02_Modular_Board_EEG_2018','https://mdpi-res.com/d_attachment/sensors/sensors-18-02140/article_deploy/sensors-18-02140.pdf'),
('03_Wireless_8Channel_Vo_2017','https://jst.vn/index.php/etsd/article/download/690/635/635'),
('04_Creamino_2019','https://cris.unibo.it/retrieve/handle/11585/661710/e1dcb339-7f32-7715-e053-1705fe0a6cc9/PP%20Creamino_A_Cost-Effective_Open-Source_EEG-Based_BCI_System.pdf'),
('05_CochlEEG_2019','https://www.etsmtl.ca/docs/unites-de-recherche/criteas/documents/tbcas2887384'),
('06_Reconfigurable_OpenEEG_2018','https://mdpi-res.com/d_attachment/sensors/sensors-18-02363/article_deploy/sensors-18-02363.pdf'),
('07_LowCost_Mobile_SSVEP_2016','https://hal.inria.fr/hal-01311643/document'),
('08_WEEGEE_2022','https://jkiees.org/archive/view_article_pdf?pid=jkiees-33-12-957'),
('09_DryElectrode_Wireless_2021','https://mdpi-res.com/d_attachment/applsci/applsci-11-04728/article_deploy/applsci-11-04728.pdf'),
('10_LowCost_Wireless_EEG_Neurofeedback_2023','https://mdpi-res.com/d_attachment/applsci/applsci-13-00096/article_deploy/applsci-13-00096.pdf'),
]
def fetch(job):
 name,url=job
 for direct in [False,True]:
  try:
   op=urllib.request.build_opener(urllib.request.ProxyHandler({})) if direct else urllib.request.build_opener(urllib.request.ProxyHandler({'http':'http://127.0.0.1:7890','https':'http://127.0.0.1:7890'}))
   req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
   with op.open(req,timeout=28) as r: b=r.read(); final=r.url
   if not b.startswith(b'%PDF'): raise ValueError('Not PDF: '+b[:60].decode('utf8','replace'))
   p=out/(name+'.pdf');p.write_bytes(b);pdf=pdfium.PdfDocument(p)
   text='\n\n'.join('[PDF page %d]\n%s'%(i+1,pdf[i].get_textpage().get_text_range()) for i in range(len(pdf)))
   (work/(name+'.txt')).write_text(text,encoding='utf8')
   v={'name':name,'url':url,'final':final,'path':str(p),'pages':len(pdf),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'direct':direct,'status':'ok'}
   print(name,'OK',len(pdf),len(b),flush=True);return v
  except Exception as e: err=str(e)
 print(name,'FAILED',err[:160],flush=True);return {'name':name,'url':url,'status':'failed','error':err}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex: results=list(ex.map(fetch,jobs))
(work/'downloads.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf8')

