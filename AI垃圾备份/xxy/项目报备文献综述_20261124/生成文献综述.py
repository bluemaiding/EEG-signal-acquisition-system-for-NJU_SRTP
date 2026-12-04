from pathlib import Path
import json,re,csv
from docx import Document
from docx.shared import Cm,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from zipfile import ZipFile
from lxml import etree
root=Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创')
w=root/'GPT中间产物/项目报备文献综述_20261124'
out=root/'文献调研'
m=json.loads((w/'综述内容.json').read_text(encoding='utf-8-sig'))
m['sections'][1]['paragraphs'][1]+='从系统层面看，AFE决定了噪声、动态范围与采样能力的重要边界，而整机性能仍需通过端到端测量确认。'
m['sections'][3]['paragraphs'][1]+='设计时还应区分测量参考与人体偏置驱动的用途，并检查保护网络对输入阻抗和噪声的影响[4]。'
m['sections'][3]['paragraphs'][2]+='选择USB或无线方案时，须同时比较有效带宽、阻塞时间、功耗和主机连接方式，不能只按接口标称速率决定采样率。'
m['sections'][4]['paragraphs'][0]='综合来看，商用仪器重视标准化测量与配套服务，开放平台便于修改和复现，国产AFE样机提供了器件应用的直接证据。国产前端的完整采集链路已有实现基础，后续工作需要进一步落实到特定硬件组合的工程验证。对本项目而言，重点是补充LHE7909-8与STM32组合下，输入保护、电源布局、驱动时序和主机软件共同作用后的可复现实测记录。'
m['sections'][4]['paragraphs'][1]+='评估方案时，应同时考察工程文件的可获得性、验证条件是否完整以及故障能否定位，而非仅比较ADC位数。'
m['sections'][5]['paragraphs'][0]=m['sections'][5]['paragraphs'][0].replace('涉及人体脑电采集时，','完成人体连接相关的电气安全检查后，涉及人体脑电采集时，')
m['sections'][4]['paragraphs'][1]='据此，项目拟以8通道原型为载体，在明确带宽、增益和输入条件的基础上，建立噪声、幅值误差、通道一致性及丢包测试记录。不同文献的测量条件不一致，不宜据其标称参数直接排列性能优劣；还需结合工程文件的可获得性、验证条件的完整性和故障定位能力评价方案的复用价值。'
m['sections'][5]['paragraphs'][0]=m['sections'][5]['paragraphs'][0].replace('完成人体连接相关的电气安全检查后，涉及人体脑电采集时，按《脑机接口研究伦理指引》落实伦理审查、知情同意和数据保护要求[14]。','在开展人体脑电采集前，拟完成电气安全检查，并按《脑机接口研究伦理指引》申请伦理审查、取得知情同意并落实数据保护要求[14]。')
# All source verification statements describe actual access, including blocked publisher requests.
m['references'][1]['scope']='official full webpage archived on 2026-11-22; reviewed locally 2026-11-24, no new live verification claimed'
m['references'][2]['scope']+='; DOI and bibliographic identity verified via Crossref title query on 2026-11-24'
m['references'][8]['scope']='partial original PDF: abstract, architecture, ring buffer, section 3.3 and conclusion; ACM live page returned 403, relied on local publisher PDF'
(w/'综述内容_定稿.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8')
flat=[]
for s in m['sections']:
 flat.append(('heading',s['heading']))
 for p in s.get('paragraphs',[]):flat.append(('p',p))
 for sub in s.get('subsections',[]):
  flat.append(('subheading',sub['heading']))
  flat += [('p',p) for p in sub['paragraphs']]
body='\n'.join(t for typ,t in flat if typ=='p')
used=set()
for group in re.findall(r'\[([\d,\-]+)\]',body):
 for part in group.split(','):
  if '-' in part:
   a,b=map(int,part.split('-'));used.update(range(a,b+1))
  else:used.add(int(part))
assert used==set(range(1,15)),used
for ref in m['references']:assert (root/ref['local']).is_file(),ref
counts={'body_characters_excluding_citations_and_whitespace':len(re.sub(r'\[[^]]+\]|\s','',body)),'body_chinese_characters':len(re.findall(r'[\u4e00-\u9fff]',body)),'approx_word_count_cjk_plus_latin_words':len(re.findall(r'[\u4e00-\u9fff]|[A-Za-z0-9]+(?:[.\-][A-Za-z0-9]+)*',re.sub(r'\[[^]]+\]','',body))),'references':len(m['references']),'sections':7}
# Authoring in the supplied sample's A4 dimensions and margins, with consistent academic typography.
d=Document()
sec=d.sections[0];sec.page_width=Cm(21);sec.page_height=Cm(29.7);sec.top_margin=Cm(2.54);sec.bottom_margin=Cm(2.54);sec.left_margin=Cm(3.175);sec.right_margin=Cm(3.175);sec.footer_distance=Cm(1.2)
styles=d.styles
for name in ['Normal','Title','Heading 1','Heading 2']:
 st=styles[name];st.font.name='Times New Roman';st.font.color.rgb=RGBColor(0,0,0);st.font.size=Pt(12)
 st.element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'宋体')
normal=styles['Normal'];normal.paragraph_format.line_spacing=Pt(20);normal.paragraph_format.space_before=Pt(0);normal.paragraph_format.space_after=Pt(0)
for name,size in [('Heading 1',12),('Heading 2',12)]:
 st=styles[name];st.font.bold=True;st.font.size=Pt(size);st.element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'黑体');st.paragraph_format.keep_with_next=True;st.paragraph_format.space_before=Pt(10 if name=='Heading 1' else 5);st.paragraph_format.space_after=Pt(3);st.paragraph_format.line_spacing=1.25
# Do not inherit underlines, paragraph borders or theme accents on the title.
title=d.add_paragraph(style='Title');title.alignment=WD_ALIGN_PARAGRAPH.CENTER
title.paragraph_format.space_after=Pt(12);title.paragraph_format.space_before=Pt(0);title.paragraph_format.line_spacing=1.25
r=title.add_run('基于国产 LHE7909-8 的8通道\n脑电信号采集系统设计文献综述');r.bold=True;r.font.size=Pt(16);r.font.name='Times New Roman';r._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'黑体');r.font.color.rgb=RGBColor(0,0,0)
def add_cited_runs(p,text,size=12):
 for token in re.split(r'(\[[\d,\-]+\])',text):
  if not token:continue
  r=p.add_run(token);r.font.name='Times New Roman';r.font.size=Pt(size);r._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'宋体')
  if re.fullmatch(r'\[[\d,\-]+\]',token):r.font.superscript=True;r.font.size=Pt(9)
for kind,text in flat:
 if kind in ['heading','subheading']:d.add_paragraph(text,style='Heading 1' if kind=='heading' else 'Heading 2')
 else:
  p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY;p.paragraph_format.first_line_indent=Pt(24);p.paragraph_format.widow_control=True;p.paragraph_format.keep_together=(text in [m['sections'][-1]['paragraphs'][0],m['sections'][4]['paragraphs'][0]]);add_cited_runs(p,text)
p=d.add_paragraph('参考文献',style='Heading 1');p.paragraph_format.space_before=Pt(0);p.paragraph_format.page_break_before=True
for ref in m['references']:
 p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.LEFT;p.paragraph_format.left_indent=Cm(.8);p.paragraph_format.first_line_indent=Cm(-.8);p.paragraph_format.line_spacing=1.15;p.paragraph_format.space_after=Pt(4);p.paragraph_format.keep_together=True
 r=p.add_run(f"[{ref['id']}] {ref['text']}");r.font.name='Times New Roman';r.font.size=Pt(10.5);r._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'宋体')
 if ref['id'] in [2,14]:
  r=p.add_run(' '+ref['url']);r.font.name='Times New Roman';r.font.size=Pt(9)
footer=sec.footer.paragraphs[0];footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=footer.add_run();r.font.name='Times New Roman';r.font.size=Pt(9)
fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');r._r.addnext(fld)
d.core_properties.title=m['title']+'文献综述';d.core_properties.subject='大学生创新训练项目报备文献综述';d.core_properties.author='';d.core_properties.keywords='脑电采集;LHE7909-8;ADS1299;STM32;文献综述';d.core_properties.comments=''
file=out/'基于国产LHE7909-8的8通道脑电信号采集系统设计_文献综述.docx'
# Regenerate only the artifact authored in this session during render correction.
# Clear template border residue in both style parts before render.
for st in d.styles:
 for b in list(st.element.iter(qn('w:pBdr'))):b.getparent().remove(b)
d.save(file)
with ZipFile(file) as zin:
 parts={n:zin.read(n) for n in zin.namelist()}
for n in ['word/styles.xml','word/stylesWithEffects.xml']:
 if n in parts:
  el=etree.fromstring(parts[n])
  for b in list(el.iter(qn('w:pBdr'))):b.getparent().remove(b)
  parts[n]=etree.tostring(el,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(file,'w',compression=8) as zout:
 for n,data in parts.items():zout.writestr(n,data)
with ZipFile(file) as z:
 assert z.testzip() is None
 for n in z.namelist():
  if n.endswith(('.xml','.rels')):etree.fromstring(z.read(n))
 xml=z.read('word/document.xml').decode('utf-8');assert 'w:tbl' not in xml
 for marker in ['TODO','待补','待核','tool_result','turn0']:assert marker not in xml
md=['# '+m['title']+'文献综述','']
for typ,t in flat:md += [('## ' if typ=='heading' else '### ' if typ=='subheading' else '')+t,'']
md+=['## 参考文献','']+[f"[{r['id']}] {r['text']}"+(' '+r['url'] if r['id'] in [2,14] else '') for r in m['references']]
(w/'文献综述_可编辑正文.md').write_text('\n'.join(md),encoding='utf-8')
with (w/'参考文献与证据定位.csv').open('w',encoding='utf-8-sig',newline='') as f:
 writer=csv.DictWriter(f,fieldnames=['id','text','url','local','scope']);writer.writeheader();writer.writerows(m['references'])
(w/'文档结构核验.json').write_text(json.dumps({'file':str(file),'counts':counts,'citations_all_used':True,'local_sources_all_exist':True,'zip_and_xml_valid':True},ensure_ascii=False,indent=2),encoding='utf-8')
print(str(file));print(json.dumps(counts,ensure_ascii=False))
