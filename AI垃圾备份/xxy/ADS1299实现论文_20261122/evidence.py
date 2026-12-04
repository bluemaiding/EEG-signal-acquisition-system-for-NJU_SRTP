import pathlib,re
w=pathlib.Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创\GPT中间产物\ADS1299实现论文_20261122')
for name,words in [('11_Compact_EEG_EMG_STM32H7_2026',['Data Availability','Limitations','noise','250 SPS','fs =']),('CochlEEG_IEEE_2019',['3) Hardware','4000','controller','Teensy','Arduino','Wi-Fi']),('RealTime_Impedance_EEG_IEEE_2020',['DOI:','TABLE','Hz','results','SPI']),('DEEGMUX_HardwareX_2026',['article','e00807','github','Zenodo','design files'])]:
 t=(w/(name+'.txt')).read_text(encoding='utf8').replace('\r','');print('\n===',name)
 for word in words:
  inds=[m.start() for m in re.finditer(re.escape(word),t,re.I)]
  for i in inds[:2]:print(word+':',t[max(0,i-100):i+650].replace('\n',' '))
