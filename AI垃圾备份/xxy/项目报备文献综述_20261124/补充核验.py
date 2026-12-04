from pathlib import Path
import urllib.request,urllib.parse,json,concurrent.futures
w=Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创\GPT中间产物\项目报备文献综述_20261124')
queries=[('Zhao','https://api.crossref.org/works?query.title='+urllib.parse.quote('Signal quality and electrode-skin impedance evaluation in the context of wearable electroencephalographic systems')+'&rows=1'),('Meng','https://dl.acm.org/doi/10.1145/3711129.3711206'),('Yu','https://dl.acm.org/doi/10.1145/3700486.3700494')]
def run(p):
 key,url=p
 try:
  op=urllib.request.build_opener(urllib.request.ProxyHandler({}));req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
  with op.open(req,timeout=18) as r: data=r.read()
  (w/(key+'_补充核验'+('.json' if key=='Zhao' else '.html'))).write_bytes(data)
  if key=='Zhao':
   for x in json.loads(data)['message']['items']:print(json.dumps({k:x.get(k) for k in ['title','author','DOI','page','published','container-title','update-to']},ensure_ascii=False))
  else: print(key,'OK',len(data))
  return {'key':key,'url':url,'status':'ok','bytes':len(data)}
 except Exception as e:print(key,str(e));return {'key':key,'url':url,'status':'unavailable','error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:r=list(pool.map(run,queries))
(w/'补充联网核验.json').write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf-8')
