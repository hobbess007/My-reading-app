# find illustrated pages in a scan: contact sheet of low-res pages
import sys,fitz
from PIL import Image,ImageDraw
i=sys.argv[1]; d=fitz.open(f'/home/user/reader/scans/{i}.pdf'); T=[]
for n,p in enumerate(d):
    w=len(p.get_text().split())
    if w<45 : 
        x=p.get_pixmap(dpi=20); im=Image.frombytes('RGB',(x.width,x.height),x.samples); im.thumbnail((110,150)); T.append((n,im))
S=Image.new('RGB',(16*112,165*((len(T)+15)//16)),'white'); D=ImageDraw.Draw(S)
for k,(n,im) in enumerate(T): S.paste(im,(k%16*112,k//16*165+12)); D.text((k%16*112,k//16*165),str(n),fill='red')
S.save(f'/tmp/sc_{i}.png'); print(i,len(d),len(T))
