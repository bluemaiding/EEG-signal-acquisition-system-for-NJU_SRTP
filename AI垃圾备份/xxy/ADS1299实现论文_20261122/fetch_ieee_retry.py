import pathlib,subprocess,json,base64,time,hashlib
import pypdfium2 as pdfium
root=pathlib.Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创');w=root/'GPT中间产物'/'ADS1299实现论文_20261122';out=root/'文献调研'/'xxy'/'ADS1299实现论文';cli=r'C:\Users\bluem\AppData\Roaming\npm\opencli.cmd'
def call(args):
 r=subprocess.run([cli,'browser','eegpapers']+args,capture_output=True,encoding='utf8',errors='replace',timeout=100)
 return r.stdout
jobs=[('PiEEG_IEEE_2022','9707969'),('8Channel_Mobile_EEG_IEEE_2018','8596959'),('RealTime_Impedance_EEG_IEEE_2020','9263533'),('EEG_ADS1299FE_IEEE_2015','7359346')]
res=[]
for name,id in jobs:
 try:
  print('Reading',name,flush=True)
  o=call(['open','https://ieeexplore.ieee.org/document/'+id]);(w/(name+'_open.json')).write_text(o,encoding='utf8')
  state=call(['state']);(w/(name+'_state.txt')).write_text(state,encoding='utf8')
  text=call(['extract']);(w/(name+'_page.json')).write_text(text,encoding='utf8')
  try:
   j=json.JSONDecoder().raw_decode(text.lstrip())[0]
   if j.get('next_start_char'):
    t2=call(['extract','--start',str(j['next_start_char'])]);(w/(name+'_page2.json')).write_text(t2,encoding='utf8')
  except:pass
  js="async () => { const s=await fetch('/stamp/stamp.jsp?tp=1'+String.fromCharCode(38)+'arnumber="+id+"');const t=await s.text(); const el=new DOMParser().parseFromString(t,'text/html').querySelector('iframe');if(!el)return {error:'No PDF iframe',tail:t.slice(-1200)};const r=await fetch(el.src); const b=new Uint8Array(await r.arrayBuffer());if(b[0]!==37||b[1]!==80)return {error:'Not PDF',status:r.status,type:r.headers.get('content-type'),head:new TextDecoder().decode(b.slice(0,200))}; let q='';for(let i=0;i<b.length;i+=8192)q+=String.fromCharCode(...b.subarray(i,i+8192));return {status:r.status,url:r.url,base64:btoa(q)}; }"
  s=call(['eval',js]); (w/(name+'_transfer.json')).write_text(s,encoding='utf8')
  j=json.JSONDecoder().raw_decode(s.lstrip())[0]
  if 'base64' not in j:raise ValueError(str(j))
  b=base64.b64decode(j['base64']);p=out/(name+'.pdf');p.write_bytes(b);pdf=pdfium.PdfDocument(p)
  t='\n\n'.join('[PDF page %d]\n%s'%(i+1,pdf[i].get_textpage().get_text_range()) for i in range(len(pdf)));(w/(name+'.txt')).write_text(t,encoding='utf8')
  v={'name':name,'id':id,'pages':len(pdf),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'status':'ok','source':'IEEE browser Nanjing University institutional access'};print('OK',name,len(pdf),flush=True)
 except Exception as e:v={'name':name,'id':id,'status':'failed','error':str(e)};print('FAIL',name,str(e)[:250],flush=True)
 res.append(v);(w/'ieee_downloads.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf8')

