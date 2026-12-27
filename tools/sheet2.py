import sys,glob,os
from PIL import Image,ImageDraw
R='/home/user/reader/src/'; out=sys.argv[1]; W=125;H=138;n=15; rows=[]
for i in sys.argv[2:]:
    fs=[l[1:-1].split('/')[-1] for l in open(f'/home/user/reader/num/{i}.txt') if l[0]=='[']
    fs=[f.strip().rstrip(']') for f in dict.fromkeys(fs)]
    S=Image.new('RGB',(W*n,12+H*((len(fs)+n-1)//n)),'white'); D=ImageDraw.Draw(S); D.text((0,0),'#### '+i,fill='blue')
    for k,f in enumerate(fs):
        im=Image.open(f'{R}{i}/img/{f}').convert('RGB'); im.thumbnail((W-4,H-14)); x,y=k%n*W,12+k//n*H; S.paste(im,(x,y+11)); D.text((x,y),f.rsplit('.',1)[0][-20:],fill='red')
    rows.append(S)
S=Image.new('RGB',(W*n,sum(r.height for r in rows)),'white'); y=0
for r in rows: S.paste(r,(0,y)); y+=r.height
S.save(out)
