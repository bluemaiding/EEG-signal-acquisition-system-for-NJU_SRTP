from pathlib import Path
from datetime import datetime,timezone
from docx import Document
from docx.shared import Cm,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from lxml import etree
from zipfile import ZipFile
import re,json,csv
w=Path(__file__).parent;root=w.parents[1];out=root/'文献调研'
raw=(w/'综述正文.txt').read_text(encoding='utf-8-sig').replace('孟星宇等','Meng等').replace('余睿等','Yu等').replace('@fig 03|6.3|','@fig 03|11.7|')
(w/'综述正文.txt').write_text(raw,encoding='utf-8')
old=json.loads((w.parent/'项目报备文献综述_20261124/综述内容_定稿.json').read_text(encoding='utf-8'))
order=[1,3,4,2,5,'cochl',6,7,8,9,10,11,12,13,14];refs=[]
for i,k in enumerate(order,1):
 if k=='cochl':r={'text':'VALENTIN O, DUCHARME M, CRÉTOT-RICHERT G, et al. Validation and benchmarking of a wearable EEG acquisition platform for real-world applications[J]. IEEE Transactions on Biomedical Circuits and Systems, 2019, 13(1): 103-111. DOI:10.1109/TBCAS.2018.2876240.','url':'https://doi.org/10.1109/TBCAS.2018.2876240','local':'文献调研/政策+ADS1299复现/ADS1299实现论文/P06_CochlEEG_可穿戴脑电系统与基准验证_2019.pdf','scope':'partial original full PDF: hardware, methods, ASSR and ERP validation; IEEE publisher webpage retrieved 2026-11-24 in two chunks'}
 else:r=dict(old['references'][k-1])
 r['id']=i;refs.append(r)
assert all((root/r['local']).exists() for r in refs)
# Reuse the supplied academic sample, rebuilding text and images in its page geometry.
d=Document(r'D:\应用数据\QQ\2_文献综述_魏征_面向宇航电源应用的紫外脉冲激光辐照实验技术.docx')
body=d._element.body
for el in list(body):
 if el.tag!=qn('w:sectPr'):body.remove(el)
sec=d.sections[0];sec.page_width=Cm(21);sec.page_height=Cm(29.7);sec.top_margin=Cm(2.54);sec.bottom_margin=Cm(2.54);sec.left_margin=Cm(3.175);sec.right_margin=Cm(3.175);sec.header_distance=Cm(1.27);sec.footer_distance=Cm(1.27)
for part in [sec.header,sec.footer]:
 for p in part.paragraphs:p.clear()
for sty in d.styles:
 for el in list(sty.element.iter(qn('w:pBdr'))):el.getparent().remove(el)
normal=d.styles['Normal'];normal.font.name='Times New Roman';normal.font.size=Pt(12);normal.font.color.rgb=RGBColor(0,0,0);normal.element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'),'宋体')
f=normal.paragraph_format;f.line_spacing=Pt(14.8);f.space_before=Pt(0);f.space_after=Pt(0);f.widow_control=True
# No content or author metadata from the unrelated sample is retained.
def font(r,size=12,cn='宋体',bold=False):
 r.font.name='Times New Roman';r.font.size=Pt(size);r.bold=bold;r.font.color.rgb=RGBColor(0,0,0)
 rf=r._element.get_or_add_rPr().get_or_add_rFonts()
 for attr in ['ascii','hAnsi','cs']:rf.set(qn('w:'+attr),'Times New Roman')
 rf.set(qn('w:eastAsia'),cn)
 for attr in ['asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme']:rf.attrib.pop(qn('w:'+attr),None)
 return r
# install semantic headings while matching the sample's Chinese font sizes
for name,size in [('Title',16),('Heading 1',15),('Heading 2',14)]:
 if name not in d.styles:
  from docx.enum.style import WD_STYLE_TYPE
  d.styles.add_style(name,WD_STYLE_TYPE.PARAGRAPH)
 st=d.styles[name];st.font.name='Times New Roman';st.font.size=Pt(size);st.font.color.rgb=RGBColor(0,0,0);st.font.bold=(name!='Title');st.element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'),'宋体');st.paragraph_format.line_spacing=1;st.paragraph_format.space_before=Pt(10 if name=='Heading 1' else 6);st.paragraph_format.space_after=Pt(5);st.paragraph_format.keep_with_next=True
p=d.add_paragraph(style='Title');p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.space_after=Pt(10);p.paragraph_format.space_before=Pt(0);p.paragraph_format.line_spacing=1.2
font(p.add_run('基于国产LHE7909-8的8通道\n脑电信号采集系统设计文献综述'),16)
for text in ['电子科学与工程学院：吴秀松  向星宇  印贤哲  陈柯酉','指导教师：姜乃卓','2026/11/24']:
 p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.space_after=Pt(8);font(p.add_run(text),14 if not text.startswith('2026') else 12)

def cited(p,text):
 for token in re.split(r'(\[[\d,\-]+\])',text):
  if not token:continue
  r=font(p.add_run(token))
  if re.fullmatch(r'\[[\d,\-]+\]',token):r.font.superscript=True;r.font.size=Pt(9)

figs=json.loads((w/'图片来源清单.json').read_text(encoding='utf-8'));ficount=0
for line in raw.splitlines():
 if not line.strip():continue
 if line.startswith('# '):d.add_paragraph(line[2:],style='Heading 1')
 elif line.startswith('## '):d.add_paragraph(line[3:],style='Heading 2')
 elif line.startswith('@fig '):
  ix,width,cap,source=line[5:].split('|');img=next((w/'图片').glob(ix+'_*.png'))
  p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;pf=p.paragraph_format;pf.space_before=Pt(7);pf.space_after=Pt(3);pf.keep_with_next=True;pf.keep_together=True;pf.line_spacing=1
  p.add_run().add_picture(str(img),width=Cm(float(width)))
  p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.keep_together=True;p.paragraph_format.space_after=Pt(7);p.paragraph_format.line_spacing=1
  font(p.add_run(cap),10.5,'黑体');font(p.add_run('\n'+source),9,'宋体')
  ficount+=1
 elif line.startswith(('摘要 ','关键词 ')):
  label,txt=line.split(' ',1);p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY;p.paragraph_format.space_after=Pt(3);font(p.add_run(label+' '),12,bold=True);cited(p,txt)
 else:
  p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY;p.paragraph_format.first_line_indent=Pt(24);cited(p,line)
p=d.add_paragraph('参考文献',style='Heading 1');p.paragraph_format.page_break_before=True;p.paragraph_format.space_before=Pt(0)
for r in refs:
 p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.LEFT;p.paragraph_format.left_indent=Cm(.65);p.paragraph_format.first_line_indent=Cm(-.65);p.paragraph_format.keep_together=True;p.paragraph_format.space_after=Pt(4);p.paragraph_format.line_spacing=Pt(12.5)
 text=f"[{r['id']}] {r['text']}"
 font(p.add_run(text),10.5)
 if r['id'] in [4,15]:font(p.add_run(' '+r['url']),9)
# Disable template grid snapping so body and compact references use their intended leading.
for para in d.paragraphs:
 grid=OxmlElement('w:snapToGrid');grid.set(qn('w:val'),'0');para._p.get_or_add_pPr().append(grid)
# add simple page number, a modest readability improvement over sample
p=sec.footer.paragraphs[0];p.alignment=WD_ALIGN_PARAGRAPH.CENTER;fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');p._p.append(fld)
d.core_properties.title='基于国产LHE7909-8的8通道脑电信号采集系统设计文献综述';d.core_properties.author='吴秀松 向星宇 印贤哲 陈柯酉';d.core_properties.subject='南京大学大学生创新训练项目文献综述';d.core_properties.last_modified_by='';d.core_properties.comments=''
d.core_properties.created=datetime(2026,11,24,4,0,tzinfo=timezone.utc);d.core_properties.modified=datetime(2026,11,24,4,0,tzinfo=timezone.utc)
file=out/'基于国产LHE7909-8的8通道脑电信号采集系统设计_文献综述_按样本修订版.docx';d.save(file)
# prune retained irrelevant sample image parts and style border residue
with ZipFile(file) as z:parts={n:z.read(n) for n in z.namelist()}
for key in ['word/styles.xml','word/stylesWithEffects.xml']:
 if key in parts:
  el=etree.fromstring(parts[key])
  for e in list(el.iter(qn('w:pBdr'))):e.getparent().remove(e)
  parts[key]=etree.tostring(el,xml_declaration=True,encoding='UTF-8',standalone=True)
# remove old image relationships that the rebuilt body no longer references
rels=etree.fromstring(parts['word/_rels/document.xml.rels']);docel=etree.fromstring(parts['word/document.xml']);ns={'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'};used=set(docel.xpath('//@r:embed|//@r:id',namespaces=ns))
removed=[]
for e in list(rels):
 if e.get('Type','').endswith('/image') and e.get('Id') not in used:removed.append('word/'+e.get('Target'));rels.remove(e)
parts['word/_rels/document.xml.rels']=etree.tostring(rels,xml_declaration=True,encoding='UTF-8',standalone=True)
for name in removed:parts.pop(name,None)
ct=etree.fromstring(parts['[Content_Types].xml'])
for el in list(ct):
 if el.get('PartName','').lstrip('/') in removed:ct.remove(el)
parts['[Content_Types].xml']=etree.tostring(ct,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(file,'w',compression=8) as z:
 for n,b in parts.items():z.writestr(n,b)
with ZipFile(file) as z:
 assert z.testzip() is None
 for name in z.namelist():
  if name.endswith(('.xml','.rels')):etree.fromstring(z.read(name))
full='\n'.join(p.text for p in d.paragraphs);assert not any(x in full for x in ['宇航','魏征','周峰','TODO'])
allused=set()
for group in re.findall(r'\[([\d,\-]+)\]',raw):
 for token in group.split(','):
  if '-' in token:
   a,b=map(int,token.split('-'));allused.update(range(a,b+1))
  else:allused.add(int(token))
assert allused==set(range(1,16)),allused
text='\n'.join(x for x in raw.splitlines() if not x.startswith('@fig'))
counts={'body_non_whitespace_characters':len(re.sub(r'\s','',text)),'body_chinese_characters':len(re.findall('[\u4e00-\u9fff]',text)),'all_paragraph_non_whitespace_characters':len(re.sub(r'\s','',full)),'figures':ficount,'references':len(refs),'citation_ids':sorted(allused),'docx':str(file)}
(w/'正文与参考文献.json').write_text(json.dumps({'raw':raw,'references':refs,'counts':counts},ensure_ascii=False,indent=2),encoding='utf-8')
(w/'结构检查.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2),encoding='utf-8')
with (w/'参考文献与证据定位.csv').open('w',encoding='utf-8-sig',newline='') as f:
 writer=csv.DictWriter(f,fieldnames=['id','text','url','local','scope']);writer.writeheader();writer.writerows(refs)
(w/'文献综述_可编辑正文.md').write_text('# 基于国产LHE7909-8的8通道脑电信号采集系统设计文献综述\n\n'+raw+'\n\n# 参考文献\n\n'+'\n\n'.join(f"[{r['id']}] {r['text']}" for r in refs),encoding='utf-8')
print(json.dumps(counts,ensure_ascii=False,indent=2))

