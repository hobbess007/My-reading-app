# swbooks.txt -> spec/<id>.txt for the 16 StoryWeaver books Matt supplied as PDFs (pictures: src/<id>/img/pN.jpg, N = PDF page)
# Header: # id | title | writer | artist | year | StoryWeaver number | words added or changed | pages left out
import re,sys,subprocess
from PIL import Image
sys.path.insert(0,'/home/user/scripts'); from openspec import trim,R
T={'rabbit-becomes-a-chef':'Translated by Magdalena Cooper.'}
PUB={'rabbit-becomes-a-chef':'Room to Read','it-s-all-the-cat-s-fault':'StoryWeaver'}
CR={('how-heavy-is-heavy',6):(.72,.62,.97,1),('stage-fright',10):(0,.1,.55,1),('stage-fright',12):(.45,0,1,1),('gul-in-space',15):(.5,0,1,1)}   # keep only this part of a picture
# kick-start-go: diagrams whose labels are only in the PDF page: part of the page to keep
KSG={6:(.02,.03,.98,.95),12:(.23,.19,.9,.76),15:(.52,.235,.93,.93),16:(.48,.07,.93,.84),17:(.49,.03,.94,.785),18:(.5,.235,.96,.93),19:(.1,.1,.63,.95),27:(.08,.2,.9,.96)}
def smart(s):
    s=re.sub(r"(^|[\s(“])'(?=\w)",r'\1‘',s).replace("'",'’'); s=re.sub(r'(^|[\s(])"',r'\1“',s).replace('"','”')
    return s.replace('...','…')
books=[]
for l in open('/home/user/scripts/swbooks.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if l.startswith('# '): books.append((l[2:].split('|'),[]))
    elif l: books[-1][1].append(l)
if __name__=='__main__':
    pdf=sys.argv[1] if len(sys.argv)>1 else None   # the kick-start-go PDF, needed once
    for h,L in books:
        h=[x.strip() for x in h]+['']*2; id,title,w,a,year,num,add,left=h[:8]; I=f'{R}src/{id}/img/'
        for n in {int(l[1:]) for l in L if l[0]=='@'}|{int(re.search(r't(\d+)',l)[1]) for l in L if l[0]=='?'}:
            if id=='kick-start-go' and n in KSG:
                if not pdf: continue
                subprocess.run(['pdftoppm','-r','150','-f',str(n),'-l',str(n),'-singlefile','-png',pdf,'/tmp/kpg'],check=True)
                im=Image.open('/tmp/kpg.png').convert('RGB'); b=KSG[n]; im=im.crop((int(im.width*b[0]),int(im.height*b[1]),int(im.width*b[2]),int(im.height*b[3])))
            else:
                im=Image.open(f'{I}p{n}.jpg').convert('RGB'); b=CR.get((id,n))
                if b: im=im.crop((int(im.width*b[0]),int(im.height*b[1]),int(im.width*b[2]),int(im.height*b[3])))
            trim(im).save(f'{I}t{n}.jpg',quality=92)
        cv=Image.open(I+'p1.jpg').convert('RGB'); cv.save(I+'cover.jpg',quality=92); cv.save(I+'credit.jpg',quality=92)
        q=next(i for i,l in enumerate(L) if l[0]=='?')
        out=[f'id: {id}',f'src: {id}',f'title: {smart(title)}',f'by: {w} and {a}' if w!=a else f'by: {w}',f'year: {year}','cover: cover.jpg','laid: yes']
        out+=[f'@t{l[1:]}.jpg' if l[0]=='@' else smart(l) for l in L[:q]]
        pub=PUB.get(id,'Pratham Books')
        out+=['!credit.jpg',smart(title),f'Written by {w}. Pictures by {a}.'+(' '+T[id] if id in T else ''),
              f'© {pub}, {year}. Published on StoryWeaver by {pub}. storyweaver.org.in/stories/{num}-{id}' if pub!='StoryWeaver' else f'© {pub}, {year}. Published on StoryWeaver. storyweaver.org.in/stories/{num}-{id}',
              'Shared under a Creative Commons Attribution 4.0 license (CC BY 4.0). creativecommons.org/licenses/by/4.0',
              'Changes for this app: page layout, voice, questions'+(', and '+add if add else '')+('; '+left if left else '')+'.']
        out+=[smart(l) for l in L[q:]]
        open(f'{R}spec/{id}.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
        n=[]; 
        for l in L[:q]:
            if l[0]=='@': n.append(0)
            else: n[-1]+=len(l.split())
        print(id,len(n),'pages, longest',max(n),'words')
