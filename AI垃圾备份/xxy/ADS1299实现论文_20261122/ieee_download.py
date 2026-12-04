import urllib.request,pathlib
op=urllib.request.build_opener(urllib.request.ProxyHandler({'http':'http://127.0.0.1:7890','https':'http://127.0.0.1:7890'}))
u='https://ieeexplore.ieee.org/stampPDF/getPDF.jsp?tp=&arnumber=8492430&ref=aHR0cHM6Ly9pZWVleHBsb3JlLmllZWUub3JnL2RvY3VtZW50Lzg0OTI0MzA='
try:
 with op.open(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Referer':'https://ieeexplore.ieee.org/document/8492430/'}),timeout=22) as r:b=r.read();print(r.status,r.url,len(b),b[:30])
 if b.startswith(b'%PDF'):pathlib.Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创\文献调研\xxy\ADS1299实现论文\CochlEEG_IEEE_2019.pdf').write_bytes(b)
except Exception as e:print(e)
