const fs=require('fs');const path=require('path');
const pkgs=String.raw`C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1119-907-0_26.1119.907.0_x64__3k8sg7r9htsxt\dependencies\node\node_modules`;
const {Document,Packer,Paragraph,TextRun,Table,TableRow,TableCell,Header,Footer,PageNumber,ExternalHyperlink,AlignmentType,HeadingLevel,WidthType,ShadingType,BorderStyle,TableLayoutType}=require(path.join(pkgs,'docx'));
const root=String.raw`D:\Desktop\知识库\03 项目\姜乃卓大创`;
const work=path.join(root,'GPT中间产物','文献调研_20261122');
const report=JSON.parse(fs.readFileSync(path.join(work,'report_content.json'),'utf8'));
const font={ascii:'Times New Roman',hAnsi:'Times New Roman',eastAsia:'宋体',cs:'Times New Roman'};
const headFont={...font,eastAsia:'黑体'};
function runs(t,size=24){const arr=[];let last=0;const re=/\[\d+(?:[–,，]\d+)*\]/g;for(const m of t.matchAll(re)){if(m.index>last)arr.push(new TextRun({text:t.slice(last,m.index),size,font}));arr.push(new TextRun({text:m[0],size:18,superScript:true,font}));last=m.index+m[0].length;}if(last<t.length)arr.push(new TextRun({text:t.slice(last),size,font}));return arr;}
const children=[];
for(const b of report.blocks){
 if(b.type==='title')children.push(new Paragraph({style:'Title',children:[new TextRun({text:b.text,font:headFont,size:36,bold:true})],alignment:AlignmentType.CENTER,spacing:{before:0,after:180}}));
 if(b.type==='meta')children.push(new Paragraph({children:[new TextRun({text:b.text,font,size:21,color:'444444'})],alignment:AlignmentType.CENTER,spacing:{after:120,line:300}}));
 if(b.type==='h1')children.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:[new TextRun({text:b.text,font:headFont,size:28,bold:true})],spacing:{before:240,after:120},keepNext:true,pageBreakBefore:b.text==='参考文献'}));
 if(b.type==='h2')children.push(new Paragraph({heading:HeadingLevel.HEADING_2,children:[new TextRun({text:b.text,font:headFont,size:25,bold:true})],spacing:{before:160,after:90},keepNext:true}));
 if(b.type==='p')children.push(new Paragraph({children:runs(b.text),alignment:AlignmentType.JUSTIFIED,indent:{firstLine:480},spacing:{line:336,after:100},widowControl:true}));
 if(b.type==='note')children.push(new Paragraph({children:[new TextRun({text:b.text,font,size:21,color:'444444'})],spacing:{line:288,after:180}}));
 if(b.type==='reference'){
  children.push(new Paragraph({children:[new TextRun({text:`[${b.id}] ${b.text} `,font,size:21}),new ExternalHyperlink({link:b.url,children:[new TextRun({text:'原始来源',font,size:21,color:'1F4E79',underline:{type:'single'}})]})],alignment:AlignmentType.LEFT,indent:{left:400,hanging:400},spacing:{line:276,after:60},widowControl:true,keepLines:true}));
 }
 if(b.type==='table'){
  children.push(new Paragraph({children:[new TextRun({text:b.caption,font,size:21,bold:true})],alignment:AlignmentType.CENTER,spacing:{before:100,after:100},keepNext:true}));
  const grid=[b.headers,...b.rows];
  const rows=grid.map((vals,i)=>new TableRow({tableHeader:i===0,cantSplit:true,children:vals.map((v,j)=>new TableCell({width:{size:b.widths[j],type:WidthType.DXA},margins:{top:100,bottom:100,left:110,right:110},shading:i===0?{type:ShadingType.CLEAR,fill:'EEEEEE'}:undefined,children:[new Paragraph({children:[new TextRun({text:v,font,size:21,bold:i===0})],alignment:AlignmentType.LEFT,spacing:{line:280,after:0}})]}))}));
  children.push(new Table({width:{size:9026,type:WidthType.DXA},columnWidths:b.widths,layout:TableLayoutType.FIXED,rows,borders:{top:{style:BorderStyle.SINGLE,size:6,color:'777777'},bottom:{style:BorderStyle.SINGLE,size:6,color:'777777'},insideHorizontal:{style:BorderStyle.SINGLE,size:4,color:'CCCCCC'},insideVertical:{style:BorderStyle.SINGLE,size:4,color:'CCCCCC'},left:{style:BorderStyle.SINGLE,size:4,color:'CCCCCC'},right:{style:BorderStyle.SINGLE,size:4,color:'CCCCCC'}}}));
  children.push(new Paragraph({spacing:{after:100},children:[]}));
 }
}
const doc=new Document({creator:'项目文献调研',title:'脑电信号采集系统政策与ADS1299成熟案例文献综述',description:'国家与地方政策、研究伦理、ADS1299成熟案例及对五模块方案的启示',styles:{default:{document:{run:{font,size:24,color:'000000'},paragraph:{spacing:{line:336,after:100}}}},paragraphStyles:[{id:'Title',name:'Title',basedOn:'Normal',next:'Normal',run:{font:headFont,size:36,bold:true,color:'000000'}},{id:'Heading1',name:'Heading 1',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:headFont,size:28,bold:true,color:'000000'},paragraph:{outlineLevel:0,keepNext:true}},{id:'Heading2',name:'Heading 2',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:headFont,size:25,bold:true,color:'000000'},paragraph:{outlineLevel:1,keepNext:true}}]},sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1250,bottom:1250,left:1440,right:1440,header:600,footer:600}}},headers:{default:new Header({children:[new Paragraph({alignment:AlignmentType.RIGHT,children:[new TextRun({text:'脑电采集系统　政策与 ADS1299 实现案例',font,size:18,color:'666666'})]})]})},footers:{default:new Footer({children:[new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({text:'第 ',font,size:18}),new TextRun({children:[PageNumber.CURRENT],font,size:18}),new TextRun({text:' 页',font,size:18})]})]})},children}]});
(async()=>{const out=path.join(root,'文献调研','xxy','脑电采集系统政策与ADS1299成熟案例文献综述.docx');fs.writeFileSync(out,await Packer.toBuffer(doc));console.log(out)})();


