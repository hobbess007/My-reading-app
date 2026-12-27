import glob,sys
from PIL import Image
for s in sys.argv[1:]:
    f=sorted(glob.glob(f'/home/user/reader/src/{s}/img/*.jpg'),key=lambda x:(len(x),x)); T=[Image.open(x).convert('RGB') for x in f]; print(s,len(T),{t.size for t in T})
    W=640; H=max(int(t.height*W/t.width) for t in T); S=Image.new('RGB',(W*3,H*((len(T)+2)//3)),'white')
    for i,t in enumerate(T): S.paste(t.resize((W,int(t.height*W/t.width))),(i%3*W,i//3*H))
    S.save(f'/tmp/bk/{s}.sheet.jpg',quality=85)
