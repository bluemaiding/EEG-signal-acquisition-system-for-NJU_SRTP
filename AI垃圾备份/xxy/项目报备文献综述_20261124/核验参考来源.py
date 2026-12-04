from pathlib import Path
import re,json,urllib.request,urllib.parse,concurrent.futures,time
root=Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创')
w=root/'GPT中间产物/项目报备文献综述_20261124'
do=['10.1155/2010/630649','10.1109/TBCAS.2022.3230500','10.3969/j.issn.1671-7104.2022.04.011','10.1145/3711129.3711206','10.1109/CISP-BMEI51763.2020.9263533']
t=(w/'PDF_对比ADS1299和LHE7909论文——南京大学.txt').read_text(encoding='utf-8')
do+=re.findall(r'10\.1145/[^\s]+',t)[:1]
print('DOIS',do,flush=True)
urls=[('crossref_'+str(i+1),'https://api.crossref.org/works/'+urllib.parse.quote(d,safe='')) for i,d in enumerate(do)]
urls += [('OpenBCI_hardware','https://raw.githubusercontent.com/OpenBCI/V3_Hardware_Design_Files/master/README.md'),('TI_ADS1299','https://www.ti.com/product/ADS1299'),('ADI_MT031','https://www.analog.com/media/en/training-seminars/tutorials/MT-031.pdf'),('ADI_MT101','https://www.analog.com/media/en/training-seminars/tutorials/MT-101.pdf')]
def fetch(pair):
 key,url=pair;errors=[]
 for mode,proxy in [('direct',{}),('local_proxy',{'http':'http://127.0.0.1:7890','https':'http://127.0.0.1:7890'})]:
  try:
   op=urllib.request.build_opener(urllib.request.ProxyHandler(proxy))
   req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (research source verification)'})
   with op.open(req,timeout=16) as response: b=response.read();ct=response.headers.get('content-type','');final=response.url
   ext='.json' if 'crossref' in key else '.pdf' if b.startswith(b'%PDF') else '.txt'
   (w/(key+ext)).write_bytes(b)
   result={'key':key,'url':url,'status':'ok','mode':mode,'bytes':len(b),'type':ct,'final_url':final,'errors':errors}
   print(key,'OK',len(b),flush=True)
   return result
  except Exception as e: errors.append(mode+': '+str(e)[:180])
 print(key,'FAILED',errors,flush=True);return {'key':key,'url':url,'status':'unavailable','errors':errors}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool: results=list(pool.map(fetch,urls))
(w/'联网来源核验.json').write_text(json.dumps({'date':'2026-11-24','scope':'existing literature verification, not systematic search','browser':'OpenCLI browser bridge unavailable; used public publisher/official HTTP endpoints','results':results},ensure_ascii=False,indent=2),encoding='utf-8')
for f in w.glob('crossref_*.json'):
 j=json.loads(f.read_text(encoding='utf-8'))['message']
 print(f.name,'\n',json.dumps({k:j.get(k) for k in ['title','author','published','container-title','volume','issue','page','article-number','DOI','relation','update-to']},ensure_ascii=False),flush=True)
