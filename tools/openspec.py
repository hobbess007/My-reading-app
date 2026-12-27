# open/<id>.json + the words read from picture-only books -> spec/<id>.txt, with credit pages. Run before build.py.
import sys,json,re
from PIL import Image,ImageChops
R='/home/user/reader/'
def trim(im,half=None):   # keep one side of a spread (the other side is only words), then cut off empty margins
    im=im.convert('RGB'); w,h=im.size
    if half: im=im.crop((int(w*half[0]),0,int(w*half[1]),h)); w,h=im.size
    d=ImageChops.difference(im,Image.new('RGB',im.size,im.getpixel((2,2)))).convert('L').point(lambda v:255 if v>24 else 0); b=d.getbbox()
    if im.getpixel((2,2))<(236,236,236) or not b: return im
    m=int(w*.02); return im.crop((max(0,b[0]-m),max(0,b[1]-m),min(w,b[2]+m),min(h,b[3]+m)))
L,Rt=(0,.5),(.5,1)
CROP={'tigs-world':{6:L,10:Rt,14:L},'foxy-joxy-plays-a-trick':{9:(0,.72),13:(.25,1)},
 'small-birds-big-adventure':{4:Rt,5:Rt,8:L,9:Rt,10:L,12:L,13:Rt,14:L},'the-pumpkin-chase':{4:Rt,5:L,6:Rt,7:L,14:L,15:Rt},
 'the-things-that-really-matter':{i:L for i in(4,6,8,10,12,14,15)}}
REF='\n"I\'m too fast and you\'re too slow. You will never catch the pumpkin pie thief!" cried the crook.'
# Words printed inside the pictures, by picture number
TYPED={
'foxy-joxy-plays-a-trick':{4:'"Watermelons for sale!"\nFoxy Joxy was a sly fox. He sold big, fresh watermelons.',5:'"Your price is too high," said Rabbit Jabbit.\n"You are asking too much," said Gia Giraffe.',6:'Foxy Joxy had a clever idea.',7:'He slit open a big watermelon, scooped out the fruit, and gobbled it up.',8:'Then he filled it with water!\nHe took a needle and thread and sewed the watermelon back together.',9:'He sold his watermelons for a cheap price.\nMany animals bought from Foxy Joxy.',10:'"This watermelon has only water in it," complained Funky Monkey.',11:'"Well, you got what you paid for," said Foxy Joxy.',12:'"We need to teach Foxy Joxy a lesson," said Ellie Elephant.',13:'The animals gathered around and came up with a plan.\n"I have an idea," said Oliver Owl.',14:'They took an empty watermelon, stuffed Foxy Joxy into it and played a game of football with it.',15:'Foxy Joxy was dizzy!\nHe learnt his lesson and never cheated again.'},
'tigs-world':{4:"Tig's mom is a scientist. She knows things.",5:"Tig's dad is a writer. He makes things up.",6:'Tig has a globe.\n"Mom, if the world is round, why don\'t the people on the bottom fall off?"',7:'"Because gravity pulls everyone towards the middle of the Earth."',8:'"Wherever you go, the Earth feels like it is below you.\nUnless you go into space. Then there\'s no down at all, and you float!"',9:'"People on the other side of the Earth think that they are the right way up… and we are upside down!\nIsn\'t that amazing!"',10:'"Dad, if the world is round, why don\'t the people on the bottom fall off?"',11:'"Oh, they used to!\nA lot of people fell off… and ended up on Saturn."',12:'"But some people got caught in the branches of trees.\nThey climbed up to the ground, and dug tunnels so they could get around without falling."',13:'"Now they\'ve built upside-down houses, and they swing between them on ropes!"',14:'Tig is pretty sure someone is making things up.',15:"But that's OK."},
'small-birds-big-adventure':{4:'Small Bird was a small bird.\nHe was very small and very birdy.',5:'Small Bird lived in a beautiful house with the Giant.\nSmall Bird loved the Giant very much. She was a kind Giant. She gave Small Bird lots of toys.',6:"Small Bird was sad when the Giant wasn't around.\nSo one day Small Bird went to go find the Giant.",8:'Small Bird flew up and up until he could see the whole world.\nHe wanted to find the Giant. Where would he land?',9:'Small Bird landed in a huge forest, filled with trees and flowers and treasure.\nSmall Bird loved playing with the shiny jewels!\nBut where was the Giant?',10:'Small Bird walked into a vast field of snow. The snow was white and soft.\nSmall Bird loved rolling around on the cool ground.\nBut where was the Giant?',11:'This time, Small Bird flew even higher into the sky. He flew among the stars and galaxies!\nHe saw the moon! He saw a comet!\nBut where was the Giant?',12:'From way up high, with his sharp birdy eyes, Small Bird saw something!\nWhat could it be?',13:'Small Bird dived down, down, down.\nWhere would he land?',14:'Small Bird landed right in the Giant\'s hands!\nHe was so happy to see her.\n"I love you, Giant!" he shrieked.',15:'The Giant held Small Bird close to her.\n"I love you too," the Giant said.'},
'the-pumpkin-chase':{4:'Miss Sunflower is crying.\n"A thief just stole my pumpkin pie! Now what will I have for dinner?" she sobs.',5:'"Don\'t cry Miss Sunflower. We will find your pumpkin pie," said Officer Zig.\n"We will catch that crook!" said Officer Zag.',6:'"Look! There he goes!" said Officer Zig.\n"Catch that crook!" said Officer Zag.',7:REF[1:],8:'They chased him up the hill… but the crook was too quick.'+REF,9:'They chased him down the riverbank but the crook rolled away.'+REF,10:'They chased him under the bridge but the crook swam away.'+REF,11:'They chased him over the fires… but the crook jumped too high.'+REF,12:'They chased him around the tree but they could not catch the crook.'+REF,13:'Officer Zig and Officer Zag did not give up. They ran and ran and ran until… SPLAT!\nThey chased him right into a wall!',14:'"Hurray! We caught the crook!" said the cops.',15:'Officer Zig and Officer Zag returned the pumpkin pie to Miss Sunflower.\n"Thank you very much," said Miss Sunflower.\nDinner time!'},
'the-things-that-really-matter':{4:'We are going on a trip. I ask Mama what to pack.\nShe says, "The things that really matter."',5:'We stop at the windmill for breakfast. The jungle gym is so much fun.\nI forget my toy.',6:'I am sad in the car, but Tando is happy.\n"Hooray! Now you can play with me!" he says.',7:'We stop at a farm to see some animals.\nTando is searching so hard for a springbok, a monkey gets away with his headphones.',8:'He is sad in the car, but I am happy.\n"Hooray! Now you can sing with me!" I say.',9:'We stop at a roaring waterfall. We are so excited, we are pushing and pulling.\nPapa falls in the water, and so does his map.',10:'He is sad in the car, but Mama is happy.\n"Hooray! Now I can help you find our way!" she says.',11:'We stop at the roadside vendor to buy some mielies.\nMama bends over to pick the best ones, and her glasses fall and break.',12:'Mama is sad in the car, but Papa is happy.\n"Hooray! Now we can find our way together!" Papa says.',13:'We stop on an ancient hill to get a view of the valley.\nPapa is making silly jokes for us to smile for the picture, but…',14:'when we get back to the car, it won\'t start. Everyone stops laughing.\n"Don\'t worry…" says Mama.\n"We can still have a good time. We are the things that really matter."',15:'And so, we do have a good time. By playing and singing and finding our way together, while enjoying the best mielies.'}}
# Pages whose lines came out of order or split, by page number in open/<id>.json
FIX={
'ammachi-s-incredible-investigation':{1:'“Oh no, the unniappams have disappeared!” said Ammachi, which means Grandma in Malayalam, a language from India.\n“Someone must have stolen them!” said Sooraj.\n“But who?” asked Ammachi.',3:'“There’s only one way to find out,” said Ammachi.\n“Oh? How?”\n“We must lay three BRILLIANT traps!”',4:'“First we need more unniappams.”\n“Aren’t they all gone?” asked Sooraj.\n“No, I hid some in the kitchen,” said Ammachi. “For emergencies!”\n“Haha! Yum!”',18:'“Hehehe!”\nNYUM-NYUM. SCRUNCH. MUNCH-MUNCH. CHOMP-CHOMP. TAKA-TAKA-TAKA.'},
'ammachi-s-amazing-machines':{1:'“Ammachi! Ammachi! Could we make coconut barfi today?” Sooraj asked his Ammachi, which means Grandma in Malayalam, a language from India.\n“PLEEEEEAASE?”',7:'“Then we CRACK the shell… like THIS!”\nKHATAK!',11:'“Now cut it into neat little slices…”\nSQUEAK SQUEAK',13:'Ammachi’s barfi was made using SIMPLE MACHINES! Simple machines make it easier to do work.\nThere are six kinds of simple machines:\n1. Inclined plane\n2. Lever\n3. Wheel and Axle',14:'4. Wedge\n5. Pulley\n6. Screw\nCan you identify the simple machines that Sooraj and Ammachi used in the process of making coconut barfi?'},
'the-pig-with-the-runaway-tail':{10:'WHOOSH! She hides behind some coral.\n“Has anybody seen my tail?” Pongal asks.\n“Why don’t you try a seaweed tail instead?” Turtle replies.\n“UGGGGH!” Pongal says. “But I want my own tail back!” She goes to look for it somewhere else.',15:'“This is very pretty,” Pongal says. She remembers all the other tails she tried on.\nHARRRUMPH! “I’m certainly not going to wear a cactus ever again!”\nBut having so many different tails is actually quite fun. Everybody else has the same one forever, she realises.',16:'Pongal comes to a decision. The tail can travel the world and have its adventures. The pig will stay back home and have her own.'},
'goby-s-noisy-best-friend':{8:'Goby closed his eyes, shivering with fright.\nCLICK, CLICK, CLICKETY CLACKET!\nOh oh, what a racket!\n“What is that terrible noise?” asked the sea bass.'},
'best-foot-forward':{10:'“There was no blackbird!” says Stick Insect.\n“It was just a trick to have some fun. / And make all those boots run! / You will agree, now that it is done / Mr Centipede sure can run!”',9:'“I have spotted a blackbird,” whispers Stick Insect. “She seems quite hungry and ready for breakfast. She cannot see me because I look like the tree bark I am resting on. But she sure can see you, dressed up in those big bright colourful boots! Run, run quickly!”\n“HAHAHA!” The Stick Insect laughs.\n“What is so funny?” asks Lady Spider, who just swung by for a visit.'},
'amazing-daisy':{7:'The following day Daisy climbed to the top of the chicken coop and flap, flap, flap, she flapped her wings.\nShe flew into the air and flapped her wings … and flapped her wings … and flapped her wings and …',8:'BAM!\nThe other chickens laughed out loud. “Ha ha ha! We told you! Chickens can’t fly!”'},
'sizwes-smile':{0:'It had been raining for days, and everyone was grumpy. Everyone except Sizwe, who woke up with a smile every morning.\n“Yoh! Sizwe! That smile is magic!” said Gogo, which means Grandma in Zulu, a language from South Africa. “Is it for me?”\nSizwe clapped his hand over his mouth. “But it’s MY smile, Gogo,” he whispered.'},
}
DROP={'goby-s-noisy-best-friend':{11,12,13,14}}
SUB=[('backthe','back the'),('closingher book.','closing her book. '),('she a passed','she passed'),('her people|','her people.|'),('noisy.The','noisy. The'),('quiet.He','quiet. He'),('gift.She','gift. She'),('“Where are you?','“Where are you?”'),('written - “','written: “'),('“These|are','“These are'),('Facts About Bananas|','Facts about bananas.|'),('for ‘finger’','for “finger”'),('Many Indian sweets are made out of bananas - Banana Payasam in Kerala, Banana Rasayana in Karnataka, Banana Halwa, Rawa Kela-Gur Mithai. Do you know some more?','Many Indian sweets are made out of bananas.')]
def join(t):   # lines cut in the middle of a sentence
    o=[]
    for x in t:
        if x.startswith('<block'): continue
        if o and (re.fullmatch(r'(Pongal says|Pongal asks|Rocky bleated|Oh nooo! I have forgotten what I mean!”|Can you help me, please\?”)\.?',x) or not re.search(r'[.!?…:”"]$',o[-1]) or x[0].islower()): o[-1]+=' '+x
        else: o.append(x)
    return o
def split(p):   # at most about 75 words on a page
    n=[len(x.split()) for x in p]
    if sum(n)<=78 or len(p)<2: return [p]
    k=min(range(1,len(p)),key=lambda i:abs(sum(n[:i])-sum(n)/2)); return split(p[:k])+split(p[k:])
BD='Made at Book Dash {}'
C={ # writer, artist, designer/editor, title, year, where from, extra change
'ammachi-s-incredible-investigation':('Vinayak Varma','Rajiv Eipe','',"Ammachi's Incredible Investigation",2019,'89567','the words that explain Ammachi'),
'the-pig-with-the-runaway-tail':('Parinita Shetty','Parvati Pillai','','The Pig With the Runaway Tail',2019,'56272',''),
'goby-s-noisy-best-friend':('Sheila Dhir','Anjora Noronha','',"Goby's Noisy Best Friend",2018,'26391',''),
'best-foot-forward':('Rustom Dadachanji','Tanvi Bhat','','Best Foot Forward',2018,'26371',''),
'too-many-bananas':('Rohini Nilekani','Angie & Upesh','','Too Many Bananas',2010,'208',''),
'ammachi-s-amazing-machines':('Rajiv Eipe','Rajiv Eipe','',"Ammachi's Amazing Machines",2017,'10118','the words that explain Ammachi'),
'annual-haircut-day':('Rohini Nilekani','Angie & Upesh','','Annual Haircut Day',2007,'283',''),
'too-much-noise':('Rohini Nilekani','Angie & Upesh','','Too Much Noise',2014,'946',''),
'get-down-rocky':('Annie Besant','Sandhya Prabhat','','Get Down, Rocky!',2019,'61394',''),
'the-elephant-in-the-room':('Sam Wilson','Michael Tymbios','Design: Thomas Pepler and Arthur Attwell.','The Elephant in the Room',2014,'Cape Town, June 2014',''),
'sizwes-smile':('Vianne Venter','Genevieve Terblanche','Design: Lauren Rycroft.',"Sizwe's Smile",2014,'Cape Town, June 2014','the words that explain Gogo'),
'amazing-daisy':('Nozizwe Herero','Siya Masuku','Design: Leona Ingram. Editor: Ester Levinrad.','Amazing Daisy!',2015,'Johannesburg, June 2015',''),
'searching-for-the-spirit-of-spring':('Mosa Mahlaba','Selina Morulane','Design: Sibusiso Mkhwanazi.','Searching for the Spirit of Spring',2015,'Johannesburg, June 2015',''),
'a-fish-and-a-gift':('Liesl Jobson','Jesse Breytenbach','Design: Andy Thesen.','A Fish and a Gift',2014,'Cape Town, June 2014',''),
'a-tiny-seed':('Nicola Rijsdijk','Maya Marshak','Design: Tarryn-Anne Anderson.','A Tiny Seed',2014,'Cape Town, August 2014',''),
'foxy-joxy-plays-a-trick':('Nahida Esmail','Mdu Ntuli','Design: Samantha Rice. Editor: Margot Bertelsmann.','Foxy Joxy Plays a Trick',2017,'Johannesburg, February 2017',''),
'tigs-world':('Sam Wilson','Dorian Dutrieux','Design: Kitso Sedumedi. Editor: Carla Lever.',"Tig's World",2017,'Cape Town, December 2017',''),
'small-birds-big-adventure':('Nick Mulgrew','Wesley van Eeden','Design: Jennifer Jacobs. Editor: Bongani Kona.',"Small Bird's Big Adventure",2016,'Cape Town, November 2016',''),
'the-pumpkin-chase':('Smangaliso Simelane','Amy-Jane Harkess','Design: Arthur Attwell. Editor: Carol Kagezi.','The Pumpkin Chase',2016,'Grahamstown, November 2016',''),
'the-things-that-really-matter':('Refiloe Moahloli','Subi Bosa','Design: Natalie Pierre-Eugene. Editor: Louis Greenberg.','The Things That Really Matter',2020,'April 2020','')}
# Matt's rule: explain every foreign word where it first appears, and say what language it is from. (words on the page, words to put there)
EXPL={
'ammachi-s-incredible-investigation':[('in Malayalam, a language from India.','in Malayalam, a language from India. Unniappams are little sweet rice cakes.'),('took them?” asked Sooraj.','took them?” asked Sooraj. Appachen means Grandpa in Malayalam.')],
'ammachi-s-amazing-machines':[('in Malayalam, a language from India.','in Malayalam, a language from India. Barfi is the Hindi word for a soft, sweet treat. Hindi is another language from India.'),('Wait for it to cool, baba!"','Wait for it to cool, baba!" (In India, baba can be a loving way to say “my dear”.)')],
'the-pig-with-the-runaway-tail':[('Langur replies.','Langur replies. A langur is a monkey with a long tail, and its name comes from Hindi, a language from India.'),('a zigzagging auto ricksha.','a zigzagging auto ricksha, a little taxi with three wheels.')],
'too-many-bananas':[('a very big pooja.','a very big pooja. Pooja is the Hindi word for a prayer ceremony. Hindi is a language from India.'),('S.S. Farms.”','S.S. Farms.” Halwa is a soft, sweet dessert, and the word is used in Hindi too.')],
'too-much-noise':[('screeching loudly at 4 am.','screeching loudly at 4 am. Koyal is the Hindi name for a bird with a very loud song. Hindi is a language from India.')],
'get-down-rocky':[('asked Appa.','asked Appa. Appa means Dad in Kannada and Tamil, two languages from India.'),('Amma corrected her.','Amma corrected her. Amma means Mom in Kannada and Tamil.')],
'sizwes-smile':[('“Is it for me?”','“Is it for me?” Yoh is how people in South Africa say “Wow!”'),('for a walk, boy!”','for a walk, boy!” (Eish is how people in South Africa say “Oh dear!”)'),('and tatas and brothers and sisters.','and tatas and brothers and sisters. Tata is a kind way to speak to an older man in Xhosa, another language from South Africa.'),('smiled at the mayor…','smiled at the mayor… (Mme means Mrs in Sesotho, one more language from South Africa.)')],
'amazing-daisy':[('top of the rondavel.','top of the rondavel. Rondavel is the word for a round house in Afrikaans, a language from South Africa.')],
'a-fish-and-a-gift':[('knew the sea too.','knew the sea too.|Oupa means Grandpa in Afrikaans, a language from South Africa, and Oupagrootjie means Great-Grandpa. A treknet is a big net that people pull in to the beach.'),('for her supper.','for her supper. Ouma means Grandma in Afrikaans.')],
'the-things-that-really-matter':[('gets away with his headphones.','gets away with his headphones.|A springbok is an animal like a deer that can jump very high. Its name is from Afrikaans, a language from South Africa.'),('buy some mielies.','buy some mielies. Mielies is the Afrikaans word for corn.')],
}
Q={}; k=None
for l in open('/home/user/scripts/openquiz.txt',encoding='utf-8'):
    l=l.strip()
    if l.startswith('#'): k=l[1:].strip(); Q[k]=[]
    elif l: Q[k].append(l)
if __name__=='__main__':
    for id,(w,a,x,title,year,frm,add) in C.items():
        I=f'{R}src/{id}/img/'; sw=frm.isdigit(); P=[]
        if id in TYPED: pages=[(f'p{n}.jpg',t.split('\n')) for n,t in TYPED[id].items()]
        else:
            d=json.load(open(f'{R}open/{id}.json')); pages=[]
            for n,(u,t) in enumerate(d['pages']):
                if (sw and n==0) or n in DROP.get(id,()): continue
                if n in FIX.get(id,{}): t=FIX[id][n].split('\n')
                else:
                    s='|'.join(t)
                    for b,c in SUB: s=s.replace(b,c)
                    t=join(s.split('|'))
                pages.append((f'p{n if sw else n+1}.jpg',t))
        out=[f'id: {id}',f'src: {id}',f'title: {title}',f'by: {w} and {a}' if w!=a else f'by: {w}',f'year: {year}','cover: cover.jpg','laid: yes']
        for a1,b1 in EXPL.get(id,[]):   # only the first place
            for z,(f,t) in enumerate(pages):
                j='|'.join(t)
                if a1 in j: pages[z]=(f,j.replace(a1,b1,1).split('|')); break
            else: sys.exit(f'{id}: not found: {a1}')
        if id in EXPL: add='the words that explain foreign words'
        for f,t in pages:
            n=int(f[1:-4]); src=I+(f's{n+4:02d}.jpg' if id=='the-elephant-in-the-room' else f)
            trim(Image.open(src),Rt if id=='the-elephant-in-the-room' else CROP.get(id,{}).get(n)).save(I+'t'+f[1:],quality=92)
            for part in split(t): out+=['@t'+f[1:]]+part
        if sw: Image.open(I+'p0.jpg').convert('RGB').save(I+'cover.jpg',quality=92)
        ch='I'*0+f"Changes for this app: page layout, voice, questions{', and '+add if add else ''}."
        if id in DROP or id in('too-many-bananas',): ch=ch[:-1]+'; some fact pages left out.' if id in DROP else ch[:-1]+'; fact page shortened.'
        if sw: Image.open(I+'p0.jpg').convert('RGB').save(I+'credit.jpg',quality=92)
        else:
            g=Image.open(R+'open/bookdash-logo.png').convert('RGBA'); c=Image.new('RGB',g.size,'#fffdf6'); c.paste(g,(0,0),g); c.save(I+'credit.jpg',quality=95)
        out+=['!credit.jpg',title,f'Written by {w}. Pictures by {a}.'+(' '+x if x else '')]
        out+=[f'© Pratham Books, {year}. Published on StoryWeaver by Pratham Books. storyweaver.org.in/stories/{frm}-{id}'] if sw else [f'Made by volunteers at a Book Dash day, {frm}. Free books for every child: bookdash.org/books/{id}']
        out+=['Shared under a Creative Commons Attribution 4.0 license (CC BY 4.0). creativecommons.org/licenses/by/4.0',ch]+Q[id]
        open(f'{R}spec/{id}.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
        print(id,len(out),max(sum(len(z.split()) for z in t) for f,t in pages))
