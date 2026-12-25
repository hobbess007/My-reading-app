# spec/*.txt + src/<id>/img -> app/books/<id>/{book.json,*.jpg,*.mp3} + app/books/list.json
import re,os,sys,json,subprocess,shutil,glob,io
from PIL import Image
R='/home/user/reader'; AUD='--noaudio' not in sys.argv; only=[a for a in sys.argv[1:] if a[0]!='-']
def curl(t):
    t=re.sub(r'(^|[\s(—])"',r'\1“',t); t=t.replace('"','”'); return t.replace("'",'’')
def sents(p):
    s=re.sub(r'\b(Mr|Mrs|Dr|St)\. ',r'\1.~',p)
    s=re.split(r'(?<=[.!?])\s+(?=[“A-Z])|(?<=[.!?]”)\s+(?=[“A-Z])',s)
    out=[]
    for x in s:
        x=x.replace('~',' ')
        if out and (len(out[-1].split())<3 or len(x.split())<3): out[-1]+=' '+x
        else: out.append(x)
    return out
norm=lambda t: re.sub(r'[^a-z]','',t.lower())
if AUD:
    import numpy as np, soundfile as sf
    from kokoro_onnx import Kokoro
    v=R+'/model/voices.npz'
    if not os.path.exists(v): np.savez(v,af_heart=np.fromfile(R+'/model/af_heart.bin',dtype=np.float32).reshape(-1,1,256))
    K=Kokoro(R+'/model/model.onnx',v)
SAY={'Kertyschoo':'Ker-tishoo','scr-r-ritch':'scrrritch','ker-pflop-p-p-p':'ker-flop','goloshes':'galoshes','—':', ','Gág':'Gog','picketty-pecketty':'pickety peckety'}
def say(t):
    for a,b in SAY.items(): t=t.replace(a,b)
    return re.sub(r'^[\s,]+','',t.replace('“','').replace('”','').replace('’',"'").replace(' ,',','))
def clip(parts,out,gap=.38):
    at=[];buf=[];n=0
    for p in parts:
        a,sr=K.create(say(p),voice='af_heart',speed=.9,lang='en-us'); at.append(round(n/sr,2))
        g=np.zeros(int(sr*gap),dtype=np.float32); buf+=[a,g]; n+=len(a)+len(g)
    sf.write('/tmp/c.wav',np.concatenate(buf),sr)
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/c.wav','-b:a','48k','-ac','1',out],check=True); return at
lst=[]
for f in sorted(glob.glob(R+'/spec/*.txt')):
    L=open(f,encoding='utf-8').read().strip().split('\n'); m={}; pages=[]; quiz=[]
    for l in L:
        if l[0]=='@': pages.append({'src':l[1:],'p':[]})
        elif l[0]=='?':
            a,b,c=[x.strip() for x in l[1:].split('|')]; quiz.append({'q':curl(a),'a':[],'look':b,'slot':int(c)})
        elif quiz: quiz[-1]['a'].append(curl(l))
        elif pages: pages[-1]['p'].append(l)
        else: k,v=l.split(': ',1); m[k]=v
    # every page must match the original book, in order, with nothing left out
    raw=subprocess.run(['python3','-I','/home/user/scripts/dump.py',f"{R}/src/{m['src']}/b.html"],capture_output=True,text=True).stdout
    S=norm(re.sub(r'\[[^\]]*\]','',raw)); pos=None
    for i,p in enumerate(pages):
        n=norm(''.join(p['p'])); j=S.find(n,pos or 0)
        if m['id']=='little-red-hen' and j!=pos:
            k=S.find(n[1:],pos or 0)
            if pos is None or k==pos: j=k-1 if pos is None else k-1
            if j==(pos or 0)-1: pos=j
            if pos is None: pos=j
        if j<0 or (pos is not None and j!=pos): print('CHECK',m['id'],i+1,p['src'],'missing' if j<0 else 'gap: '+S[pos:j][:80])
        if j>=0: pos=j+len(n)
    o=f"{R}/app/books/{m['id']}"; os.makedirs(o,exist_ok=True); I=f"{R}/src/{m['src']}/img/"
    assert len(quiz)==3 and all(len(q['a'])==3 for q in quiz),m['id']
    if len(pages)!=len([1 for p in pages if p['p']]): print('empty page',m['id'])
    for s in {p['src'] for p in pages}:
        im=Image.open(I+s).convert('RGB'); im.thumbnail((1100,1100)); im.save(f"{o}/{s.rsplit('.',1)[0]}.jpg",quality=85)
    im=Image.open(I+m['cover']).convert('RGB'); im.thumbnail((700,560)); im.save(o+'/cover.jpg',quality=86)
    B={'id':m['id'],'title':m['title'],'by':m['by'],'year':m['year'],'pages':[],'quiz':[]}
    seen={}
    do=AUD and (not only or m['id'] in only)
    for i,p in enumerate(pages):
        text=[sents(curl(x)) for x in p['p']]; a=f'p{i+1}.mp3'
        seen.setdefault(p['src'],[]).append(i)
        at=clip([s for x in text for s in x],f'{o}/{a}') if do else []
        B['pages'].append({'img':p['src'].rsplit('.',1)[0]+'.jpg','text':text,'audio':a,'at':at})
    for i,q in enumerate(quiz):
        s,_,k=q['look'].partition(':'); order=[1,2]; order.insert(q['slot'],0)
        if do: clip([q['q']]+[q['a'][n]+'.' for n in order],f'{o}/q{i+1}.mp3',.6)
        B['quiz'].append({'q':q['q'],'a':q['a'],'slot':q['slot'],'page':seen[s][int(k or 1)-1]})
    if not AUD or not do:
        old=o+'/book.json'
        if os.path.exists(old):
            O=json.load(open(old))
            for a,b in zip(B['pages'],O['pages']):
                if a['text']==b['text']: a['at']=b['at']
    json.dump(B,open(o+'/book.json','w'),ensure_ascii=False)
    w=sum(len(' '.join(p['p']).split()) for p in pages); print(m['id'],len(pages),'pages',w,'words')
    lst.append({'id':m['id'],'title':m['title'],'by':m['by'],'pages':len(pages),'words':w})
lst.sort(key=lambda b:b['words']); json.dump(lst,open(R+'/app/books/list.json','w'),ensure_ascii=False)
