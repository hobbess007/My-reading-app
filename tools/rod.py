# Winnie-the-Pooh: turns the popgun picture into a toy fishing rod, and joins two small strips of Eeyore and his tail
from PIL import Image,ImageDraw
D='/home/user/reader/src/67098/img/'
im=Image.open(D+'illus16.jpg').convert('L'); im=im.resize((im.width*4,im.height*4),3); d=ImageDraw.Draw(im)
def line(p,w): d.line(p,fill=15,width=w,joint='curve'); [d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=15) for x,y in p]
d.polygon([(172,640),(250,585),(300,572),(380,562),(392,580),(330,610),(208,706)],fill=255)      # the stock
d.polygon([(512,440),(640,410),(786,362),(792,398),(765,410),(655,452),(516,512)],fill=255)       # the barrel
line([(136,648),(180,652),(222,650)],7); line([(222,650),(218,716)],7)                               # shirt hem, shorts
line([(250,585),(262,650),(300,690)],3); line([(224,668),(300,640),(350,612)],3); line([(300,600),(312,690)],3); line([(222,690),(290,690),(355,668)],3)
line([(262,560),(330,570),(384,556)],7); line([(222,650),(268,618),(345,588)],6)
line([(286,612),(395,552)],15); line([(505,488),(640,437),(790,372)],9); line([(505,488),(600,452)],13); line([(774,380),(773,420)],4)
im.resize((im.width//2,im.height//2),1).convert('RGB').save(D+'rod.jpg',quality=92)
a,b=[Image.open(D+f'illus{n}.jpg').convert('RGB') for n in(41,42)]; w=max(a.width,b.width)
o=Image.new('RGB',(w,a.height+b.height+20),'white'); o.paste(a,((w-a.width)//2,0)); o.paste(b,((w-b.width)//2,a.height+20)); o.save(D+'tail.jpg',quality=92)
im.crop((0,0,1000,1200)).save('/tmp/pooh/z.png')
