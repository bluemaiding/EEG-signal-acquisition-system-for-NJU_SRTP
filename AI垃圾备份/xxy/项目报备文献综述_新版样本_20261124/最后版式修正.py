from pathlib import Path
w=Path(__file__).parent;p=w/'综述正文.txt';t=p.read_text(encoding='utf-8').replace('原图3、图4；上部为三维渲染图。','原图3、图4；左侧为三维渲染图。').replace('已有文献完成了国产前端相关系统和人体实验[10,11]。','已有文献完成了国产前端相关系统和人体实验。')
p.write_text(t,encoding='utf-8')
p=w/'生成修订文献综述.py';s=p.read_text(encoding='utf-8-sig');s=s.replace("if r['id'] in [4,15]:text+=' '+r['url']\n font(p.add_run(text),10.5)","font(p.add_run(text),10.5)\n if r['id'] in [4,15]:font(p.add_run(' '+r['url']),9)")
p.write_text(s,encoding='utf-8')
