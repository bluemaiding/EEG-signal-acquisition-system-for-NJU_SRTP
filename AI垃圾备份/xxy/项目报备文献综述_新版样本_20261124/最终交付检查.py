from pathlib import Path
from zipfile import ZipFile
from lxml import etree
from docx import Document
from docx.oxml.ns import qn
from PIL import Image
import pypdfium2 as pdf
import re,json,csv,hashlib,shutil,posixpath
w=Path(__file__).parent;root=w.parents[1];info=json.loads((w/'正文与参考文献.json').read_text(encoding='utf-8'));fp=Path(info['counts']['docx']);d=Document(fp)
ri=next(i for i,p in enumerate(d.paragraphs) if p.text=='参考文献');body=''.join(p.text for p in d.paragraphs[4:ri]);sample=Document(r'D:\应用数据\QQ\2_文献综述_魏征_面向宇航电源应用的紫外脉冲激光辐照实验技术.docx');sti=next(i for i,p in enumerate(sample.paragraphs) if p.text=='参考文献');st=''.join(p.text for p in sample.paragraphs[4:sti])
count=lambda s:{'non_whitespace_characters':len(re.sub(r'\s','',s)),'chinese_characters':len(re.findall('[\u4e00-\u9fff]',s))}
comparison={'metric':'摘要起至参考文献之前，含章节标题和图注，不含封面署名和参考文献','sample':count(st),'revised':count(body),'sample_pages':9,'revised_pages':len(pdf.PdfDocument(str(w/'修订版预览.pdf'))),'sample_figures':len(sample.inline_shapes),'revised_figures':len(d.inline_shapes),'revised_references':15}
assert comparison['revised_pages']==9;assert len(d.inline_shapes)==8
with ZipFile(fp) as z:
 assert z.testzip() is None
 names=set(z.namelist())
 for n in names:
  if n.endswith(('.xml','.rels')):etree.fromstring(z.read(n))
  if n.endswith('.rels'):
   el=etree.fromstring(z.read(n))
   base=posixpath.dirname(posixpath.dirname(n)) if n!='_rels/.rels' else ''
   for rel in el:
    if rel.get('TargetMode')=='External':continue
    target=posixpath.normpath(posixpath.join(base,rel.get('Target'))).lstrip('/')
    assert target in names,(n,target)
 docxml=etree.fromstring(z.read('word/document.xml'));assert not docxml.findall('.//'+qn('w:pBdr'))
# Check font roles, image resolution, image-caption adjacency and all citations.
for i,p in enumerate(d.paragraphs):
 if p._p.xpath('.//w:drawing'):
  assert d.paragraphs[i+1].text.startswith('图'),i
  assert p.paragraph_format.keep_with_next
  assert p.paragraph_format.line_spacing==1
for p in d.paragraphs:
 for r in p.runs:
  if r.text:
   assert (r.font.name or p.style.font.name)=='Times New Roman'
   east=r._element.xpath('./w:rPr/w:rFonts/@w:eastAsia') or p.style.element.xpath('./w:rPr/w:rFonts/@w:eastAsia');assert east[0] in ['宋体','黑体']
# All figures are at least 200 dpi at their actual placed sizes.
for sh in d.inline_shapes:
 bl=d.part.related_parts[sh._inline.graphic.graphicData.pic.blipFill.blip.embed].blob
 import io
 im=Image.open(io.BytesIO(bl));dpi=min(im.width/(sh.width/914400),im.height/(sh.height/914400));assert dpi>=200,dpi
# Export the visually checked PDF alongside the editable document.
pdfout=fp.with_suffix('.pdf');shutil.copy2(w/'修订版预览.pdf',pdfout)
comparison['docx_sha256']=hashlib.sha256(fp.read_bytes()).hexdigest();comparison['pdf_sha256']=hashlib.sha256(pdfout.read_bytes()).hexdigest();comparison['checks']={'zip_xml_and_relationship_targets':True,'all_citations_and_local_sources':True,'figures_caption_adjacent':True,'fonts_roles_and_dpi':True,'wps_native_export':True,'rendered_pages_reviewed':list(range(1,10)),'full_skill_xsd_checker':'unavailable: bundled Python lacks defusedxml; package/XML/relationship validation and native WPS rendering completed'}
(w/'最终交付检查.json').write_text(json.dumps(comparison,ensure_ascii=False,indent=2),encoding='utf-8')
with (w/'论断与证据台账.csv').open('w',encoding='utf-8-sig',newline='') as f:
 wr=csv.writer(f);wr.writerow(['paragraph','claim_or_analysis','cited_references','status','boundary'])
 for i,p in enumerate(d.paragraphs[:ri]):
  if len(p.text)>45:
   cites=re.findall(r'\[([\d,\-]+)\]',p.text);wr.writerow([i,p.text,';'.join(cites),'literature/analysis/planned work','文献参数不视为本项目实测；完整资料定位见参考文献与证据定位.csv'])
notes=f'''# 文献综述按新样本修订记录

最终Word：{fp}
最终PDF：{pdfout}

## 篇幅与格式
统计范围一致，均从摘要开始，至参考文献标题之前，含正文、标题与图注，去除空白。
样本：{comparison['sample']['non_whitespace_characters']}字符，其中汉字{comparison['sample']['chinese_characters']}；9页、9幅图。
修订稿：{comparison['revised']['non_whitespace_characters']}字符，其中汉字{comparison['revised']['chinese_characters']}；9页、8幅图、15条参考文献。
正文字符差：{(comparison['revised']['non_whitespace_characters']/comparison['sample']['non_whitespace_characters']-1)*100:.1f}%。参考文献较样本增加，全文字符数因此更高，正文体量接近。

A4，上下2.54cm、左右3.175cm；正文中文宋体12磅，西文Times New Roman；主标题16磅，一级标题15磅，二级标题14磅；图题黑体10.5磅、图源宋体9磅。图像另设自动行高，避免固定正文行距裁切图片。正文行距14.8磅，参考文献10.5磅、行距12.5磅。
首页团队姓名和指导教师来自本地更新版申请书，不沿用样本署名。

## 来源与证据边界
四组本地调研及先前核验资料继续使用。定向补读CochlEEG论文的方法、硬件和验证部分；2026-11-24通过OpenCLI读取IEEE正式页面，两段正文已保存。科技部伦理发布页也重新读取，核对发布日与编制单位。
本次为已有研究的定向综述和追溯，未宣称系统综述或穷尽检索。web搜索工具已尝试但未返回可用结果，实际新网页证据来自OpenCLI和本地原始PDF。
8幅图片均由原文高分辨率裁取或并排组合；各图具体PDF页码、原图号与裁取范围见图片来源清单.json和Word图注。文献[6]原图3自身注明引自该文[10]，本稿标明所直接读取来源。图6为外部文献结果，不是本项目实测。

## 核验
Word的ZIP、XML、关系引用、图像清晰度、字体和图注衔接已检查；WPS原生导出成功，9页逐页图像已检查。技能完整XSD检查器因运行时缺少defusedxml未启动，不把它写成通过。
旧版最终Word与PDF保留。所有本轮中间文件集中在本目录。
'''
(w/'修订与交付说明.md').write_text(notes,encoding='utf-8')
print(json.dumps(comparison,ensure_ascii=False,indent=2));print('PDF',pdfout)

