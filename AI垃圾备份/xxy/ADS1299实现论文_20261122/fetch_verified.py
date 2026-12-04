import pathlib,urllib.request,concurrent.futures,json,hashlib
import pypdfium2 as pdfium
root=pathlib.Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创');w=root/'GPT中间产物'/'ADS1299实现论文_20261122';out=root/'文献调研'/'xxy'/'ADS1299实现论文'
jobs=[('Portable_Multichannel_STM32_2022','https://zgylqxzz.xml-journal.net/cn/article/pdf/preview/10.3969/j.issn.1671-7104.2022.04.011.pdf'),('DEEGMUX_HardwareX_2026','https://zaguan.unizar.es/record/171831/files/texto_completo.pdf?version=1'),('ADS1299_Experimental_Study_2018','https://mdpi-res.com/d_attachment/sensors/sensors-18-01899/article_deploy/sensors-18-01899.pdf')]
def f(j):
 name,url=j;last=''
 for direct in [False,True]:
  try:
   op=urllib.request.build_opener(urllib.request.ProxyHandler({} if direct else {'http':'http://127.0.0.1:7890','https':'http://127.0.0.1:7890'}))
   with op.open(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=24) as r:b=r.read()
   assert b.startswith(b'%PDF'),'Not PDF';p=out/(name+'.pdf');p.write_bytes(b);pdf=pdfium.PdfDocument(p)
   t='\n\n'.join('[PDF page %d]\n%s'%(i+1,pdf[i].get_textpage().get_text_range()) for i in range(len(pdf)));(w/(name+'.txt')).write_text(t,encoding='utf8')
   print(name,len(pdf),t[:400],flush=True);return {'name':name,'url':url,'pages':len(pdf),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'status':'ok'}
  except Exception as e:last=str(e)
 print(name,'FAIL',last,flush=True);return {'name':name,'url':url,'status':'failed','error':last}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:v=list(ex.map(f,jobs))
(w/'downloads_verified.json').write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf8')
