# contact sheet of finished pages: picture + words, for checking they belong together
import json,sys,textwrap
from PIL import Image,ImageDraw,ImageFont
R='/home/user/reader/app/books/'; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
cells=[]
for id in sys.argv[2:]:
    for i,p in enumerate(json.load(open(f'{R}{id}/book.json'))['pages']): cells.append((id,i+1,p))
n=9;W=205;H=235; S=Image.new('RGB',(W*n,H*-(-len(cells)//n)),'white'); D=ImageDraw.Draw(S)
for k,(id,i,p) in enumerate(cells):
    x,y=k%n*W,k//n*H; im=Image.open(f"{R}{id}/{p['img']}"); im.thumbnail((W-6,125)); S.paste(im,(x+2,y+13)); D.text((x+2,y),f'{id[:16]} {i}',fill='red',font=F)
    t=' '.join(s.replace('\n','/') for q in p['text'] for s in q); 
    if len(t)>205: t=t[:125]+' … '+t[-75:]
    D.multiline_text((x+2,y+140),'\n'.join(textwrap.wrap(t,32)[:7]),fill='black',font=F,spacing=1)
S.save(sys.argv[1])
