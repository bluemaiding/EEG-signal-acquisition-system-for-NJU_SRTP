import pathlib,json,zipfile,re,urllib.parse,hashlib
import pypdfium2 as pdfium
from lxml import etree
from PIL import Image,ImageOps,ImageDraw
root=pathlib.Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创');w=root/'GPT中间产物'/'ADS1299实现论文_20261122';o=root/'文献调研'/'xxy';qa=w/'排版检查';qa.mkdir(exist_ok=True)
d=pdfium.PdfDocument(w/'论文导读_排版核验.pdf');imgs=[]
for i in range(len(d)):
 im=d[i].render(scale=1.25).to_pil().convert('RGB');im.save(qa/f'page-{i+1:02}.png');thumb=im.copy();thumb.thumbnail((298,421));tile=Image.new('RGB',(318,455),'#c9d0d8');tile.paste(thumb,((318-thumb.width)//2,22));ImageDraw.Draw(tile).text((10,4),str(i+1),fill='black');imgs.append(tile)
for start in range(0,len(imgs),6):
 batch=imgs[start:start+6];sheet=Image.new('RGB',(318*3,455*2),'white')
 for j,im in enumerate(batch):sheet.paste(im,((j%3)*318,(j//3)*455))
 sheet.save(qa/f'contact-{start//6+1}.png')
with zipfile.ZipFile(o/'ADS1299成熟实现案例与论文逐篇解读.docx') as z:
 for n in z.namelist():
  if n.endswith('.xml') or n.endswith('.rels'):etree.fromstring(z.read(n))
 rel=etree.fromstring(z.read('word/_rels/document.xml.rels'));links=[x.get('Target') for x in rel if x.get('TargetMode')=='External'];print('DOCX XML: OK; links:',len(links))
 text=''.join(etree.fromstring(z.read('word/document.xml')).itertext());assert all('P%02d'%i in text for i in range(1,11))
html=(o/'ADS1299论文阅读索引.html').read_text(encoding='utf8');bad=[]
for x in re.findall(r'href="([^"]+)"',html):
 if not x.startswith(('http:','https:','#')):
  dest=o/urllib.parse.unquote(x)
  if not dest.exists():bad.append(str(dest))
assert not bad,bad
papers=json.loads((w/'paper_guide_content.json').read_text(encoding='utf8'));report=[]
for p in papers:
 f=o/'ADS1299实现论文'/p['file'];pdf=pdfium.PdfDocument(f);s=pdf[0].get_textpage().get_text_range();assert 'ADS1299' in ''.join(pdf[i].get_textpage().get_text_range() for i in range(len(pdf))),p['id'];report.append({'id':p['id'],'title':p['title'],'pages':len(pdf),'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'file':p['file']})
(w/'最终核验.json').write_text(json.dumps({'word_pages':len(d),'paper_count':len(papers),'pdf_pages_total':sum(x['pages'] for x in report),'docx_xml':'OK','html_local_links':'OK','papers':report},ensure_ascii=False,indent=2),encoding='utf8')
print('Word pages:',len(d),'Papers:',len(report),'PDF pages:',sum(x['pages'] for x in report),'HTML links: OK')
for i in range(len(d)):
 s=d[i].get_textpage().get_text_range().replace('\r',''); print('PAGE',i+1,'chars',len(s),s[:85].replace('\n',' / '),s[-65:].replace('\n',' / '))
