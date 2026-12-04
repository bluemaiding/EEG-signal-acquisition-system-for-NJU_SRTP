import urllib.request
op=urllib.request.build_opener(urllib.request.ProxyHandler({'http':'http://127.0.0.1:7890','https':'http://127.0.0.1:7890'}))
for url in ['https://www.mdpi.com/2076-3417/13/1/96','https://mdpi-res.com/d_attachment/sensors/sensors-18-02140/article_deploy/sensors-18-02140.pdf']:
 try:
  with op.open(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=20) as r: b=r.read();print(r.status,len(b),b[:45])
 except Exception as e: print(type(e).__name__,str(e))
