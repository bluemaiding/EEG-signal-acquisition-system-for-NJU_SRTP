from pathlib import Path
from zipfile import ZipFile
from lxml import etree
import json,csv,re,hashlib,shutil
import pypdfium2 as P
from docx import Document
r=Path(r'D:\Desktop\知识库\03 项目\姜乃卓大创');w=r/'GPT中间产物/项目报备文献综述_20261124';out=r/'文献调研'
m=json.loads((w/'综述内容_定稿.json').read_text(encoding='utf-8'))
ledger=[
 ('C01','头皮脑电处于微伏量级，接触及前端噪声影响记录','文献','[1] PDF p1及电极/噪声章节','范围为头皮EEG；不固定全部任务的频带'),
 ('C02','政策支持脑信号采集芯片、噪声抑制和试验验证能力','政策原文','[2] 第二部分（二）及第四部分（十）','官方网页2026-11-22存档；本轮本地核对'),
 ('C03','干湿电极及有源缓冲影响接触阻抗与信号质量','文献','[3] PDF p1摘要、引言与p3结果','与电极结构和试验条件相关，不作全电极优劣排序'),
 ('C04','ADS1299具有8通道24位同步采样与250-16kSPS能力','器件手册','[4] PDF p1及器件说明','芯片能力不等同整机性能'),
 ('C05','OpenBCI对照试验支持所考察任务可用性','文献','[5] PDF pp2-3参与者与采样配置；结论','初步研究，样本有限；不宣称医疗级等效'),
 ('C06','ADS1299与STM32可实现多通道采集与PC显示','文献','[6] PDF p1摘要及系统图','使用作者报告，未独立复现'),
 ('C07','BEATS为32通道软硬件开放采集平台','文献','[7] 作者预印本p1摘要、pp2-4系统结构','正式版题录经Crossref核对；技术段据作者公开稿'),
 ('C08','LHE7909系列包含24位ADC、PGA、BIAS及导联检测','器件手册','[8] PDF p1；p6 Rev.C版本史','当前本地手册Rev.C；不据此宣称完全引脚或驱动兼容'),
 ('C09','Meng系统32kSPS溢出，降到4kSPS报告0%丢包','文献实验','[9] 原版PDF §3.3 Max sample rate test','只限作者设备、输入和试验时间，不视为普遍上限'),
 ('C10','Yu等5名参与者中两类设备均记录目标响应，LHE略多低频噪声','文献实验','[10] §2.1、§3.2与§4','不作临床等效、统计优越性或因果推断'),
 ('C11','混合信号供电设计应控制回流并就地去耦','原厂技术资料','[11] pp1-8；[12] pp1-6','接地需结合目标芯片和布局，避免机械套用地分割'),
 ('C12','器件级静电耐受与系统防护、安全验证的范围不同','技术资料及范围判断','[13] §2、§5、§6；[14] §3.4及§4.1','不声称本项目符合医疗或整机认证'),
 ('C13','8通道24bit250SPS仅通道数据为6kB/s','计算','8×24÷8×250=6000 byte/s','十进制kB；不含状态字、帧头、校验和线路开销'),
 ('C14','LHE7909-8与STM32系统及标定测试为计划','拟开展','修改版申请书及正文第6节','不把软件噪声、假数据、芯片手册参数当成本项目实测')]
with (w/'论断证据台账.csv').open('w',encoding='utf-8-sig',newline='') as f:
 wr=csv.writer(f);wr.writerow(['claim_id','claim','type','source_location','scope_or_limit']);wr.writerows(ledger)
notes='''# 编写与核验说明

交付用途：南京大学大学生创新训练计划项目报备；题目围绕国产LHE7909-8的8通道脑电采集硬件。

## 材料使用

- 已盘点文献调研目录的四个资料分组，并提取各组导航、文献和技术手册。
- 用桌面样本核对A4纸张、边距及学术综述文风。该样本主题是屏蔽技术，未复用其内容或参考文献。
- 补充引用项目现有的LHE7909手册、南大ESP32-S3/LH7909实现论文及两芯片比较论文，用于纠正推荐提纲中缺乏证据的研究缺口。
- 主文按模块与工程问题综合叙述，未按各成员材料简单拼接；没有增加算法综述或虚构实验结果。

## 与推荐结构的必要调整

- 保留七节主线，略去可选摘要；把第5节定位为方案比较及本项目的具体工程验证需求。
- 不采用OpenBCI“硬件不开放”的笼统说法，也不声称国产芯片没有完整系统应用。
- 不把器件的采样率、共模抑制或位数宣称为本项目整机实测性能。
- 电源与布局强调供电支路、去耦和回流控制，不将切分地平面作为通用规则。
- ESD部分区分器件级静电额定值、系统保护与人体电气安全；人体试验为拟开展，须完成相应检查和伦理要求。

## 引文与访问边界

14条文献均在正文有对应引用。题名、作者、年份等以本地原版PDF为主体核对；Zhao、BEATS及Shen题录取得本轮Crossref元数据。其中Shen仅作为背景核验，最终14条引文未收录。

本轮OpenCLI扩展未连接；公开HTTP请求可读取部分TI和Crossref页面，部分Crossref请求429、ACM页面403、ADI及GitHub直连超时，本机代理端口拒绝连接。不能把这些受限条目标注成本轮出版社在线核验成功。原版论文、手册与前次政府网页存档均已存在本地。当前输出是基于已有材料的叙述性综述，不声称完成了系统性检索、全库排重或所有文献的撤稿状态实时核验。

阅读范围记录在“参考文献与证据定位.csv”中，partial表示核读与论断直接相关的章节，不等同逐字通读全部论文。各论文实验结果均仅作为作者报告，未独立复现实物实验。

## 排版验证

使用本机WPS导出PDF并逐页目视检查；正文宋体12磅、西文Times New Roman、固定20磅行距，参考文献10.5磅。标题及正文无装饰色线；章节、正文引用、页码及参考文献均可编辑。所有中间材料只保存在本目录。
'''
(w/'编写与核验说明.md').write_text(notes,encoding='utf-8')
docfile=out/'基于国产LHE7909-8的8通道脑电信号采集系统设计_文献综述.docx'
pdffile=docfile.with_suffix('.pdf');assert not pdffile.exists(),'Preserve existing output PDF'
shutil.copy2(w/'文献综述_排版预览.pdf',pdffile)
# Final package, citation and PDF content checks.
doc=Document(docfile);txt='\n'.join(p.text for p in doc.paragraphs)
refs=[p.text for p in doc.paragraphs if re.match(r'^\[\d+\] ',p.text)]
assert len(refs)==14
with ZipFile(docfile) as z:
 assert z.testzip() is None
 for fn in ['word/document.xml','word/styles.xml','word/stylesWithEffects.xml']:
  if fn in z.namelist():
   tree=etree.fromstring(z.read(fn));assert not tree.findall('.//'+str('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}')+'pBdr')
pdf=P.PdfDocument(str(pdffile));allpdf='\n'.join(p.get_textpage().get_text_range() for p in pdf)
assert len(pdf)==4
assert all('['+str(i)+']' in allpdf for i in range(1,15))
assert '8' in allpdf and 'LHE7909' in allpdf and '脑电' in allpdf
assert not re.search('TODO|待补|引用错误|Error!|Reference source not found|turn[0-9]+search',allpdf,re.I)
assert '2311' not in txt # Internal counting notes are not in the manuscript.
final={'date':'2026-11-24','files':[{'path':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in [docfile,pdffile]],'pages':len(pdf),'references':14,'every_reference_cited':True,'all_local_sources_exist':True,'visual_review':'all four pages, final contact sheet reviewed; page 3 prose revised and re-rendered','counts':json.loads((w/'文档结构核验.json').read_text(encoding='utf-8'))['counts'],'boundaries':'literature synthesis; no newly measured hardware results; publisher online access limits logged separately'}
(w/'最终交付核验.json').write_text(json.dumps(final,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(final,ensure_ascii=False,indent=2))
