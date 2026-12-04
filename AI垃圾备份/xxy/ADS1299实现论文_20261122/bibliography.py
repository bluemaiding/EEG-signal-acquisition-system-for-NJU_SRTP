import pathlib,json,re
w=pathlib.Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创\GPT中间产物\ADS1299实现论文_20261122')
for n in ['PiEEG_IEEE_2022','8Channel_Mobile_EEG_IEEE_2018','RealTime_Impedance_EEG_IEEE_2020','EEG_ADS1299FE_IEEE_2015']:
 s=(w/(n+'_page.json')).read_text(encoding='utf-8-sig');j=json.JSONDecoder().raw_decode(s.lstrip())[0];t=j['content']; print('\n===',n)
 for key in ['Date of Conference','Date Added','DOI:','Published in:','Page(s)']:
  i=t.find(key);print(t[max(0,i-50):i+450])

