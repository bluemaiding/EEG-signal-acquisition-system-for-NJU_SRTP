from pathlib import Path
import pypdfium2 as pdf
from PIL import Image,ImageDraw
w=Path(__file__).parent;d=pdf.PdfDocument(str(w/'修订版预览.pdf'));out=w/'排版核验';out.mkdir(exist_ok=True);thumbs=[]
for i,p in enumerate(d):
 im=p.render(scale=1.5).to_pil().convert('RGB');im.save(out/f'page-{i+1}.png');im.thumbnail((330,467));tile=Image.new('RGB',(350,495),'#cccccc');tile.paste(im,((350-im.width)//2,4));ImageDraw.Draw(tile).text((8,476),str(i+1),fill='black');thumbs.append(tile)
 text=p.get_textpage().get_text_range();print(i+1,len(text),text[:75].replace('\r\n',' '), 'LAST',text[-90:].replace('\r\n',' '))
allim=Image.new('RGB',(350*3,495*((len(thumbs)+2)//3)),'white')
for i,im in enumerate(thumbs):allim.paste(im,((i%3)*350,(i//3)*495))
allim.save(out/'总览.png')
