from pathlib import Path
from html import escape
from lxml import html
import json,shutil,hashlib
root=Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创')
work=root/'GPT中间产物/政策网页跳转_20261122'
backup=work/'原离线网页备份'
backup.mkdir(exist_ok=True)
manifest=json.loads((root/'GPT中间产物/政策网页存档_20261122/保存核验清单.json').read_text(encoding='utf-8'))
checks=[]
for item in manifest:
 path=Path(item['file']); url=item['source']
 old=path.read_text(encoding='utf-8')
 d=html.fromstring(old)
 title=d.xpath('string(//h1)') or d.xpath('string(//title)')
 assert title and url.startswith('https://')
 saved=backup/path.name
 if not saved.exists(): shutil.copy2(path,saved)
 page=f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta http-equiv="refresh" content="0;url={escape(url,quote=True)}">
  <title>{escape(title)}｜打开原网页</title>
  <script>window.location.replace({json.dumps(url,ensure_ascii=True)});</script>
  <style>body{{font-family:"Microsoft YaHei",sans-serif;line-height:1.8;max-width:800px;margin:64px auto;padding:24px;color:#25384a}}a{{color:#126482;overflow-wrap:anywhere}}h1{{font-size:25px}}</style>
</head>
<body>
  <h1>{escape(title)}</h1>
  <p>正在打开对应的政策网页。若未自动跳转，请点击下面的链接：</p>
  <p><a id="policy-source" href="{escape(url,quote=True)}">打开原始政策网页</a></p>
  <p>本文件需要通过浏览器打开；若显示源码，请使用旁边同名的 Internet 快捷方式（.url）。</p>
</body>
</html>
'''
 path.write_text(page,encoding='utf-8')
 shortcut=path.with_suffix('.url')
 assert not shortcut.exists(),f'Existing shortcut: {shortcut}'
 shortcut.write_bytes(('[InternetShortcut]\r\nURL='+url+'\r\n').encode('utf-8'))
 verify=html.fromstring(path.read_text(encoding='utf-8'))
 assert verify.xpath('string(//meta[@http-equiv="refresh"]/@content)')=='0;url='+url
 assert verify.xpath('string(//a[@id="policy-source"]/@href)')==url
 script=verify.xpath('string(//script)')
 assert json.loads(script.removeprefix('window.location.replace(').removesuffix(');'))==url
 assert shortcut.read_text(encoding='utf-8').splitlines()==['[InternetShortcut]','URL='+url]
 checks.append({'html':str(path),'shortcut':str(shortcut),'source':url,'verified':'meta refresh, JavaScript target, fallback link, Internet shortcut target','sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
index=root/'文献调研/xxy/资料索引.html'
s=index.read_text(encoding='utf-8')
shutil.copy2(index,work/'资料索引_修改前.html')
for item in manifest:
 name=Path(item['file']).name
 s=s.replace(f'href="政策相关/{name}">离线网页</a>',f'href="政策相关/{name}">打开原网页</a>')
index.write_text(s,encoding='utf-8')
(work/'跳转核验清单.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf-8')
print('Updated HTML redirects:',len(checks))
print('Created Internet shortcuts:',len(checks))
print('All 28 URL target checks passed. Existing offline HTML backed up; index labels updated.')
