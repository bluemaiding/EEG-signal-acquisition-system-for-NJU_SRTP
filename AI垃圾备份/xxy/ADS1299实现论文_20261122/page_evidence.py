import pathlib,re
w=pathlib.Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创\GPT中间产物\ADS1299实现论文_20261122')
checks={'11_Compact_EEG_EMG_STM32H7_2026':['Firmware and Data Protocol','Limitations and Future','clock-driven acquisition','Validation'], 'RealTime_Impedance_EEG_IEEE_2020':['2K','2k','125','125 Hz','250 Hz','testing','1000','16k'], 'DEEGMUX_HardwareX_2026':['Design files summary','Validation and characterization','Operation instructions','Arduino Nano'],'CochlEEG_IEEE_2019':['3) Hardware','4000 Hz','RESULTS','DISCUSSION'],'8Channel_Mobile_EEG_IEEE_2018':['DRDY','MATLAB','Python','C#','250','500']}
for n,terms in checks.items():
 t=(w/(n+'.txt')).read_text(encoding='utf8').replace('\r','');print('\n'+n)
 for term in terms:
  m=re.search(re.escape(term),t,re.I)
  if m:
   page=re.findall(r'\[PDF page (\d+)\]',t[:m.start()])[-1];print('p'+page, t[max(0,m.start()-60):m.start()+450].replace('\n',' '))
