from pathlib import Path
import pypdfium2 as pdf
w=Path(__file__).parent; root=w.parents[1]
for key,path,ps in [('ads',root/'文献调研/电源模块资料/04_TI_ADS1299数据手册.pdf',[0,20]),('ground',root/'文献调研/电源模块资料/02_ADI_MT-031混合信号接地.pdf',[2,3,4,5]),('esd',root/'文献调研/静电防护/zhcafm2.pdf',[2,3,4,5])]:
 d=pdf.PdfDocument(str(path));(w/key).mkdir(exist_ok=True)
 for i in ps:
  page=d[i]; page.render(scale=1.3).to_pil().save(w/key/f'page-{i+1}.png')
  print(key,'PAGE',i+1,page.get_textpage().get_text_range()[:180])
