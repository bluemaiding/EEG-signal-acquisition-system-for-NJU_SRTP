import json,pathlib,re
w=pathlib.Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创\GPT中间产物\ADS1299实现论文_20261122');s=(w/'PiEEG_IEEE_2022_page.json').read_text(encoding='utf8');j=json.JSONDecoder().raw_decode(s.lstrip())[0];print(j['content'][:2200])
