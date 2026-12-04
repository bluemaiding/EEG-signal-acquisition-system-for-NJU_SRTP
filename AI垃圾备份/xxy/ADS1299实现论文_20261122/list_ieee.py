import pathlib,json,re
w=pathlib.Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创\GPT中间产物\ADS1299实现论文_20261122')
for p in w.glob('IEEE_search_extract*.json'):
 j=json.JSONDecoder().raw_decode(p.read_text(encoding='utf-8-sig').lstrip())[0];t=j['content'];print('\n'.join(dict.fromkeys(re.findall(r'### \[(.*?)\]\((.*?)\)',t).__str__().split('X'))) if False else '')
 for title,url in dict.fromkeys(re.findall(r'### \[(.*?)\]\((.*?)\)',t)):print(title,url)
