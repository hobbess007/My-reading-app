import sys,glob,os
from PIL import Image,ImageDraw
d,out=sys.argv[1:3]; fs=sorted(glob.glob(d+'/*')); n=10; W=190;H=200
S=Image.new('RGB',(W*n,H*((len(fs)+n-1)//n)),'white'); D=ImageDraw.Draw(S)
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); sz=im.size; im.thumbnail((W-6,H-20)); x,y=i%n*W,i//n*H; S.paste(im,(x,y+14)); D.text((x,y),os.path.basename(f)[:20]+' %dx%d'%sz,fill='red')
S.save(out)
