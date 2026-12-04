const fs=require('fs'),path=require('path');
const pkgs=String.raw`C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1119-907-0_26.1119.907.0_x64__3k8sg7r9htsxt\dependencies\node\node_modules`;
const {Document,Packer,Paragraph,TextRun,Table,TableRow,TableCell,Header,Footer,PageNumber,ExternalHyperlink,AlignmentType,HeadingLevel,WidthType,ShadingType,BorderStyle,TableLayoutType}=require(path.join(pkgs,'docx'));
const root=String.raw`D:\Desktop\知识库\03 项目\姜乃卓大创`,work=path.join(root,'GPT中间产物','ADS1299实现论文_20261122'),out=path.join(root,'文献调研','xxy');
const papers=JSON.parse(fs.readFileSync(path.join(work,'paper_guide_content.json'),'utf8'));
const font={ascii:'Times New Roman',hAnsi:'Times New Roman',eastAsia:'宋体',cs:'Times New Roman'},head={...font,eastAsia:'黑体'};
const kids=[];
function p(text,opt={}){return new Paragraph({children:[new TextRun({text,font,size:24,...opt.run})],spacing:{line:320,after:120},alignment:AlignmentType.LEFT,...opt});}
function h(text,br=false){return new Paragraph({heading:HeadingLevel.HEADING_1,pageBreakBefore:br,children:[new TextRun({text,font:head,size:30,bold:true,color:'173D61'})],spacing:{before:80,after:160},keepNext:true});}
function label(key,text){return new Paragraph({children:[new TextRun({text:key+'　',font:head,bold:true,size:24}),new TextRun({text,font,size:24})],spacing:{line:330,after:140},widowControl:true});}
function link(label,url){return new ExternalHyperlink({link:url,children:[new TextRun({text:label,font,size:21,color:'185B9A',underline:{type:'single'}})]});}
function table(headers,rows,widths){return new Table({width:{size:9026,type:WidthType.DXA},columnWidths:widths,layout:TableLayoutType.FIXED,rows:[headers,...rows].map((r,i)=>new TableRow({tableHeader:i===0,cantSplit:true,children:r.map((v,j)=>new TableCell({width:{size:widths[j],type:WidthType.DXA},margins:{top:90,bottom:90,left:100,right:100},shading:i===0?{type:ShadingType.CLEAR,fill:'E7EEF5'}:undefined,children:[p(v,{spacing:{line:270,after:0},run:{size:21,bold:i===0}})]}))})),borders:{top:{style:BorderStyle.SINGLE,size:6,color:'AEBCCD'},bottom:{style:BorderStyle.SINGLE,size:6,color:'AEBCCD'},insideHorizontal:{style:BorderStyle.SINGLE,size:4,color:'D8E0E8'},insideVertical:{style:BorderStyle.SINGLE,size:4,color:'D8E0E8'}}});}
kids.push(new Paragraph({children:[new TextRun({text:'ADS1299 成熟实现案例\n与论文逐篇解读',font:head,bold:true,size:36})],spacing:{after:200},alignment:AlignmentType.CENTER}));
kids.push(p('姜乃卓大创 · xxy 文献调研　｜　核验日期：2026年11月22日',{alignment:AlignmentType.CENTER,run:{size:21,color:'596B7D'}}));
kids.push(p('本次精选10篇完整论文，共102页原文，其中4篇通过南京大学机构权限从IEEE获取；BEATS、Frey提供作者开放稿。重点回答每篇做了什么、系统怎样实现、进行了哪些验证，以及对你负责的嵌入式和上位机有什么用。'));
kids.push(h('建议阅读顺序'));
kids.push(p('先读 P01 → P03 → P04，建立STM32系统全貌、理解采集与通信分工，再看完整开源系统。接着读P02扩展电极接触质量功能；设计验收实验时读P06与P09；没有信号源时的进一步验证参考P08。'));
kids.push(table(['编号','主要问题','阅读定位'],papers.map(x=>[x.id,x.short,x.kind]),[850,3900,4276]));
kids.push(p('证据边界：已发表且有样机、完整开源、完成全面性能基准测试是不同证据。本指南保留每篇的测试条件与局限；作者报告结果未经我们独立复现。',{run:{size:21,color:'485B6D'},spacing:{before:170,line:290,after:120}}));
kids.push(new Paragraph({children:[link('打开HTML索引与论文PDF','./ADS1299论文阅读索引.html')],spacing:{after:100}}));
for(const a of papers){
 kids.push(h(a.id+'　'+a.short,true));
 kids.push(new Paragraph({children:[new TextRun({text:a.title,font:head,bold:true,size:28})],spacing:{line:330,after:150},keepNext:true}));
 kids.push(p(a.authors,{run:{size:21,color:'495A6B'},spacing:{line:270,after:80}}));
 kids.push(p(a.bib,{run:{size:21,color:'495A6B'},spacing:{line:270,after:80}}));
 kids.push(new Paragraph({children:[new TextRun({text:'DOI：',font,size:21}),link(a.doi,'https://doi.org/'+a.doi)],spacing:{line:270,after:80}}));
 kids.push(p('全文状态：'+a.version,{run:{size:21,color:'495A6B'},spacing:{line:280,after:180}}));
 for(const [key,t] of [['purpose','做什么'],['route','怎么实现'],['test','做了哪些验证'],['learn','你能参考什么'],['limit','需要保留的边界']])kids.push(label(t,a[key]));
 kids.push(p('建议先读：'+a.pages,{run:{size:22},spacing:{line:300,after:130}}));
 kids.push(new Paragraph({children:[link('打开本地论文PDF','./ADS1299实现论文/'+a.file),new TextRun({text:'　　',font}),link('原始来源',a.url),...(a.code?[new TextRun({text:'　　',font}),link('配套设计与代码',a.code)]:[])],spacing:{line:280,after:80}}));
}
kids.push(h('怎样用于你们的五模块设计',true));
kids.push(table(['模块','先参考','要解决的问题'],[['电极输入','P02、P06、P09','接触阻抗、参考电极、测量与对照条件'],['脑电模拟前端','P01、P04、P08','外围结构、可复现电路、模拟输入测试'],['主控单片机','P01、P02、P03','初始化、DRDY、SPI DMA、缓存、组帧'],['电源管理','P01、P04、P05、P06','电源域、隔离、电池与功耗'],['数据传输与电脑端','P03、P04、P05、P06','USB/无线、流控、波形保存和事件标记']],[2100,2300,4626]));
kids.push(p('五个功能模块不要求五块独立PCB。你负责的固件和上位机横跨主控与传输部分。ADS1299案例主要用来借鉴结构与验证方法；LHE7909的引脚、寄存器、时序、数据格式和吞吐量需要按目标芯片逐项核对。',{spacing:{before:180,line:330,after:150}}));
kids.push(h('两个可配合论文使用的开源工程'));
kids.push(p('OpenBCI Cyton：配合P09、P10看成熟设备的硬件结构、上位机生态和实验依据；不是新增论文。HackEEG：ADS1299＋Arduino Due/SAM3X8E，适合参考采集、USB传输与Python客户端；项目代码不等同于经过同行评议的论文。'));
kids.push(new Paragraph({children:[link('OpenBCI硬件','https://github.com/OpenBCI/V3_Hardware_Design_Files'),new TextRun({text:'　',font}),link('OpenBCI上位机','https://github.com/OpenBCI/OpenBCI_GUI')],spacing:{after:100}}));
kids.push(new Paragraph({children:[link('HackEEG硬件','https://github.com/starcat-io/hackeeg-shield'),new TextRun({text:'　',font}),link('固件','https://github.com/starcat-io/hackeeg-driver-arduino'),new TextRun({text:'　',font}),link('Python客户端','https://github.com/starcat-io/hackeeg-client-python')],spacing:{after:120}}));
kids.push(h('筛选与交付说明'));
kids.push(p('没有纳入使用ADS1298的方案，也没有用数据手册或主要介绍TI评估板的文章凑数。所有选入文件都核对了PDF签名、页数、题名与正文用途。BEATS和Frey为作者公开稿；PiEEG按2021年会议记录，2022年是IEEE入库年份。'));
kids.push(p('论文PDF放在“ADS1299实现论文”子文件夹。可检索的HTML索引及CSV题录与本Word同目录；中间笔记、检索记录、下载日志和排版检查统一位于项目的“GPT中间产物”文件夹。'));
const doc=new Document({creator:'xxy项目文献调研',title:'ADS1299成熟实现案例与论文逐篇解读',description:'10篇系统实现和验证论文的逐篇指南',styles:{default:{document:{run:{font,size:24},paragraph:{spacing:{line:330,after:120}}}}},sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1180,bottom:1180,left:1440,right:1440,header:520,footer:520}}},headers:{default:new Header({children:[p('姜乃卓大创　｜　ADS1299实现论文',{alignment:AlignmentType.RIGHT,run:{size:18,color:'637385'},spacing:{line:240,after:0}})]})},footers:{default:new Footer({children:[new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({text:'第 ',font,size:18}),new TextRun({children:[PageNumber.CURRENT],font,size:18}),new TextRun({text:' 页',font,size:18})]})]})},children:kids}]});
(async()=>{const pth=path.join(out,'ADS1299成熟实现案例与论文逐篇解读.docx');fs.writeFileSync(pth,await Packer.toBuffer(doc));console.log(pth)})();
