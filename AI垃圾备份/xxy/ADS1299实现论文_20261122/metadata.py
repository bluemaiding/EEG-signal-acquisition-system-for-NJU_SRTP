import pathlib,re,json
w=pathlib.Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创\GPT中间产物\ADS1299实现论文_20261122')
for name in ['PiEEG_IEEE_2022','8Channel_Mobile_EEG_IEEE_2018','RealTime_Impedance_EEG_IEEE_2020','CochlEEG_IEEE_2019','DEEGMUX_HardwareX_2026']:
 t=(w/(name+'.txt')).read_text(encoding='utf8').replace('\r','');print('\n===',name,'DOI',list(dict.fromkeys(re.findall(r'10\.\d{4,9}/[^\s]+',t)))[:8])
 if name=='PiEEG_IEEE_2022':
  for term in ['TECHNICAL','250 samples','ADS1299']:
   for m in list(re.finditer(term,t))[-2:]:print(t[max(0,m.start()-180):m.start()+1300])
 if name=='CochlEEG_IEEE_2019':
  i=t.find('3) Hardware');print(t[i:i+2600]);print(t[-12000:-9000])
