from pathlib import Path
from lxml import html,etree
from urllib.parse import urljoin
from copy import deepcopy
import re,json,hashlib
from html import escape
root=Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创')
out=root/'文献调研/xxy/政策相关'
work=root/'GPT中间产物/政策网页存档_20261122'
src=root/'GPT中间产物/文献调研_20261122/来源快照'
index=root/'文献调研/xxy/资料索引.html'
original=index.read_text(encoding='utf-8')
(work/'资料索引_保存前.html').write_text(original,encoding='utf-8')
rows=re.findall(r'<tr>.*?</tr>',original,re.S)[1:8]
urls=[re.search('href="([^"]+)"',r).group(1) for r in rows]
specs=[
('01_关于推动未来产业创新发展的实施意见_2024.html','P01_国家未来产业意见.html','//*[@id="con_con"]','关于推动未来产业创新发展的实施意见','工业和信息化部等七部门｜工信部联科〔2024〕12号','正文全文。',''),
('02_关于推动脑机接口产业创新发展的实施意见_2025.html','P02_国家脑机接口产业意见.html','//*[@id="con_con"]','关于推动脑机接口产业创新发展的实施意见','工业和信息化部等七部门｜工信部联科〔2025〕164号','正文全文。',''),
('03_第十五个五年规划纲要_2026.html','P07.html','//div[contains(concat(" ",normalize-space(@class)," ")," moe-detail-box ")]','中华人民共和国国民经济和社会发展第十五个五年规划纲要','教育部网站转载｜2026年3月14日','网页全文；可按 Ctrl+F 搜索“脑机接口”。',''),
('04_江苏省脑机接口产业创新发展行动方案_2026.html','P03_江苏行动方案通知.html','//div[@class="ui-box-detail_easy"]','江苏省脑机接口产业创新发展行动方案','江苏省工业和信息化厅等九部门｜苏工信数据〔2026〕69号｜苏商通政策库转载','转载页正文全文。',''),
('05_南京市脑机接口行动方案_发文通知_2026.html',None,'//div[@class="biaoge"]','关于印发《南京市推进脑机接口产业创新突破行动方案（2026—2030年）》的通知','南京市科学技术局等六部门｜宁科〔2025〕148号','本页保存官方发文通知；行动方案完整正文在原网页 DOCX 附件中，本页保留附件入口，附件未保存到本地。',''),
('06_脑机接口研究伦理指引_发布页_2024.html','P05page.html','//div[@class="details"]','《脑机接口研究伦理指引》和《人—非人动物嵌合体研究伦理指引》发布','科学技术部｜2024年2月2日','本页为发布通知，指引全文请打开同文件夹的本地 PDF。','脑机接口研究伦理指引_2024.pdf'),
('07_涉及人的神经技术医学研究伦理指引_发布页_2025.html','P06page.html','//div[@class="details"]','《涉及人的神经技术医学研究伦理指引》和《自动驾驶伦理指引》发布','科学技术部｜2025年7月23日','本页为发布通知，指引全文请打开同文件夹的本地 PDF。','涉及人的神经技术医学研究伦理指引_2025.pdf')]
css='''body{font-family:"Microsoft YaHei","Noto Sans CJK SC",sans-serif;background:#f3f5f7;color:#202b35;margin:0;line-height:1.9}main{max-width:980px;margin:30px auto;padding:38px 46px;background:white;border-radius:12px}h1{font-size:27px;line-height:1.55}header{border-bottom:2px solid #226078;padding-bottom:20px;margin-bottom:26px}.meta,.note{color:#536472;font-size:14px}.note{background:#edf4f7;padding:12px 16px}a{color:#146381;overflow-wrap:anywhere}article,article *{box-sizing:border-box;max-width:100%!important}article{font-size:17px;overflow-wrap:break-word}article p{margin:0 0 14px;line-height:1.95!important}table{border-collapse:collapse;width:100%!important;font-size:14px}td,th{border:1px solid #d6dfe5;padding:8px}img{height:auto}button,input,select{display:none}@media(max-width:700px){main{margin:0;padding:22px}h1{font-size:22px}}@media print{body{background:white}main{margin:0;padding:0}.note{background:white}}'''
manifest=[]
for i,(filename,snapshot,xpath,title,meta,note,pdf) in enumerate(specs):
 raw=(src/snapshot).read_text(encoding='utf-8') if snapshot else (work/'南京政策_DOM.json').read_text(encoding='utf-8-sig')
 if not snapshot: (work/'南京政策_原始网页.html').write_text(raw,encoding='utf-8')
 d=html.fromstring(raw)
 selected=d.xpath(xpath)
 assert selected,(filename,xpath)
 e=deepcopy(selected[0])
 for x in list(e.xpath('.//script|.//style|.//iframe|.//noscript|.//form')):
  x.drop_tree()
 # Keep original policy text and paragraph structure, remove web-only behaviour and layout dependencies.
 for x in e.iter():
  if not isinstance(x.tag,str): continue
  for a in list(x.attrib):
   if a.lower().startswith('on') or a in ['style','class','id','width','height']: del x.attrib[a]
  if x.tag=='a' and x.get('href'):
   href=x.get('href')
   if href.lower().startswith('javascript:'): del x.attrib['href']
   else: x.set('href',urljoin(urls[i],href))
  if x.tag=='img':
   # QR codes and UI images are not part of the policy wording.
   x.set('src',urljoin(urls[i],x.get('src','')))
 # Remove QR/print UI and remote images, retaining meaningful text and all attachment links.
 for x in list(e.xpath('.//img')): x.drop_tree()
 text=e.text_content()
 assert len(text)>100,(filename,'empty')
 assert '\ufffd' not in text,(filename,'encoding')
 pdf_link=f'<p><a href="{escape(pdf)}">打开本地指引全文 PDF</a></p>' if pdf else ''
 content=html.tostring(e,encoding='unicode',method='html')
 page=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}｜网页离线存档</title><style>{css}</style></head><body><main><header><p class="meta">政策网页离线存档 · 2026-11-22</p><h1>{escape(title)}</h1><p class="meta">{escape(meta)}</p><p><a href="{escape(urls[i],quote=True)}">打开原始政策网页</a>　<a href="../资料索引.html">返回资料索引</a></p><p class="note">{escape(note)} 保留原网页正文，采用本地阅读排版；未改写或概括原文。外部附件入口需要联网。</p>{pdf_link}</header><article>{content}</article></main></body></html>'''
 path=out/filename
 assert not path.exists() or path.read_text(encoding='utf-8')==page,f'Different existing file: {path}'
 path.write_text(page,encoding='utf-8')
 verify=html.fromstring(path.read_text(encoding='utf-8'))
 assert ''.join(verify.xpath('//article')[0].text_content().split())==''.join(text.split())
 for a in verify.xpath('//a[@href]'):
  h=a.get('href')
  if not re.match(r'^[a-zA-Z][\w+.-]*:',h) and not h.startswith('#'):
   assert (path.parent/h).resolve().exists(),h
 manifest.append(dict(file=str(path),source=urls[i],source_snapshot=str(src/snapshot) if snapshot else str(work/'南京政策_原始网页.html'),text_chars=len(text),bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),note=note))
 newrow=rows[i]
 if i<5: newrow=newrow.replace('在线阅读',f'<a href="政策相关/{filename}">离线网页</a>')
 else:
  newrow=newrow.replace('参考资料/','政策相关/')
  newrow=newrow.replace('离线原件</a>','离线原件</a><br>'+f'<a href="政策相关/{filename}">离线网页</a>')
 original=original.replace(rows[i],newrow)
index.write_text(original,encoding='utf-8')
(work/'保存核验清单.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps([{'file':Path(x['file']).name,'chars':x['text_chars'],'bytes':x['bytes']} for x in manifest],ensure_ascii=False,indent=2))
print('Verified 7 HTML files; article text unchanged by serialization; local links exist; policy index updated.')
