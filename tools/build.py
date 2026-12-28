# spec/*.txt + src/<id>/img -> app/books/<id>/{book.json,*.jpg,*.mp3} + app/books/list.json
import re,os,sys,json,subprocess,shutil,glob,io
from PIL import Image
R='/home/user/reader'; AUD='--noaudio' not in sys.argv; only=[a for a in sys.argv[1:] if a[0]!='-']
def curl(t):
    t=t.replace(' / ','\n'); t=re.sub(r"(^|[\s(—\"])'(?=[A-Z])(?!T(was|is|ill)\\b)",r'\1‘',t)
    t=re.sub(r'(^|[\s(—])"(?=[\w‘(—’\'£])',r'\1“',t); t=t.replace('"','”'); return t.replace("'",'’')
def sents(p):
    s=re.sub(r'\b(Mr|Mrs|Dr|St|T(?=\. W)|C(?=\. Rob)|P(?=\. Bear))\. ',r'\1.~',p)
    s=re.sub(r'([.!?][”’)]*)\n',r'\1\n\0',s)
    s=re.split(r'\0|(?<=[.!?])\s+(?=[“(A-Z])|(?<=[.!?][”)])\s+(?=[“(A-Z])',s)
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
    from kokoro_onnx.pauses import _quiet_frames,_run_around; import onnxruntime as ort; so=ort.SessionOptions(); so.intra_op_num_threads=1
    K=Kokoro.from_session(ort.InferenceSession(R+'/model/model-t.onnx',so),v)   # model.onnx with the length of every sound as a second output (timed.py)
SAY={'Kertyschoo':'Ker-tishoo','scr-r-ritch':'scrrritch','ker-pflop-p-p-p':'ker-flop','goloshes':'galoshes','—':', ','Gág':'Gog','picketty-pecketty':'pickety peckety'}
SAY.update({'£3 19 11-3/4':'three pounds, nineteen shillings, and eleven pence three farthings','22/9':'twenty-two and nine','1/3':'one and three','Jan. 1st':'January first','compts':'compliments','Comment vous portez vous':'Common voo portay voo','Skelghyl':'Skelgill','Weser':'Vayzer',
 "yo’r e’en":'your een',"yo’r noses reet i’ th’ wind":'your noses reet in the wind','tatter’t boggart':'tattered boggart','ge’man':'gentleman','roll’t':'rolled','larnt':'learnt','powler’t':'powlered','th’ huntin’-day':'the huntin day','o’ summat':'o summat','Lunnon':'Lunnun','larnt':'learnt',"’ticing":'enticing',"’ticed":'enticed',"’live":'alive',"’normous":'enormous'})
SAY.update({'Ep-pe, pep-pe, kak-ke':'Eppy, peppy, kacky','Hil-lo, hol-lo, hel-lo':'Hillo, hollo, hello','Ziz-zy, zuz-zy, zik':'Zizzy, zuzzy, zick'})
sys.path.insert(0,'/home/user/scripts'); from sounds import fix,pace,NOISES,WORDS
from speak import pieces
from kokoro_onnx.tokenizer import Tokenizer; TK=Tokenizer()
def sound(p):   # the sounds to speak when sounds.py corrects this sentence, else None
    if not re.search(WORDS,p): return None
    a=TK.phonemize(say(p),'en-us'); b=fix(p,a); return b if b!=a else None
def say(t):
    t=re.sub(r"([^\s.,;:!?—-])\s*\n",r'\1, ',t).replace('\n',' ')
    t=re.sub(r'\b[A-Z]{3,}\b',lambda m:m[0].lower(),t)
    for a,b in [*NOISES.items(),*SAY.items()]: t=t.replace(a,b)
    return re.sub(r'^[\s,]+','',t.replace('“','').replace('”','').replace('’',"'").replace('‘','').replace(' ,',','))
import hashlib
CA=R+'/cache/'; os.makedirs(CA,exist_ok=True)
OUT=['']
# Character voices: the same storyteller, shifted. speaker: (half steps up or down, speed)
VOICES={'narrator':(0,.9),'pooh':(-4,.84),'piglet':(5.5,1.0),'eeyore':(-6,.76),'rabbit':(1.5,1.0),'owl':(-2,.8),'kanga':(2.5,.86),'roo':(7,1.0),'robin':(4,.92)}
# Voices for all the other books: who/books.txt and who/oz.txt
MORE={'bigm':(-5.5,.84),'man':(-4,.88),'oldm':(-3.5,.82),'man2':(-2.5,.92),'bigw':(-2,.86),'mid':(-1,.96),'woman2':(1,.95),'granny':(1.5,.82),'woman':(2.3,.9),'teen':(3,.95),'boy':(4,.94),'girl':(5,.95),'small':(6,1.0),'tiny':(7.5,1.0),'computer':(-3,1.0),'straw':(-1.5,1.0),'tin':(-4,.86),'lion':(-6.5,.84)}
def book_cast(id):   # the voice of every quoted piece of a short book, in order, as a function piece number -> voice
    for l in open('/home/user/scripts/who/books.txt',encoding='utf-8'):
        if l[0]=='#' or l.split('|')[0].strip()!=id: continue
        _,d,r=[x.strip() for x in l.split('|')]; w={}
        for x in filter(None,r.split(';')):
            v,n=x.split(':')
            for y in n.split(','):
                a,_,b=y.strip().partition('-')
                for k in range(int(a),int(b or a)+1):
                    if k in w: print('CHECK voice given twice',id,k)
                    w[k]=v.strip()
        assert d in MORE or d=='narrator',(id,d); assert all(v in MORE or v=='narrator' for v in w.values()),(id,w)
        return d,w
def cast(sent,spk):   # one sentence -> [(speaker, words)], neighbours with the same speaker joined
    o,_=pieces(sent,cast.open); cast.open=_; r=[]
    for q,x in o:
        w=next(spk) if q else 'narrator'
        if r and r[-1][0]==w: r[-1][1]+=' '+('“'+x+'”' if q else x)
        else: r.append([w,'“'+x+'”' if q else x])
    return r
def shift(a,st):   # higher or lower without changing the speed. Raised voices keep the shape of the mouth sounds, so the words stay clear
    if not st: return a
    st=min(st,6); pad=np.zeros(4800,np.float32)   # silence after the words, or the filter cuts off the last sound
    p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',f'rubberband=pitch={2**(st/12)}:pitchq=quality'+(':formant=preserved' if st>0 else ''),'-f','f32le','-'],input=np.concatenate([a,pad]).astype(np.float32).tobytes(),capture_output=True,check=True)
    b=np.frombuffer(p.stdout,np.float32)[:len(a)+1200]; return b*min(1.5,np.sqrt((a**2).mean()/max(1e-9,(b**2).mean())))
PAUSE='commas 1'   # change this name when the pauses change, so that every page is recorded again
def spoken(x,v):   # one spoken piece before shifting. The plain recording and its timings are kept on disk, so voices and pauses can change without speaking it again
    f=R+'/raw/'+hashlib.sha1(f'{x}|{v}|timed'.encode()).hexdigest()
    if not os.path.exists(f+'.json'):
        a,_,t=K.create_timed(x,voice='af_heart',speed=v,lang='en-us',is_phonemes=True); u=f'{f}.{os.getpid()}.flac'; sf.write(u,np.clip(a,-1,1),24000); os.replace(u,f+'.flac')
        json.dump([[i.phoneme,round(i.end,3)] for i in t if i.phoneme in ',;:—…'],open(f'{f}.{os.getpid()}','w')); os.replace(f'{f}.{os.getpid()}',f+'.json')
    return pauses(sf.read(f+'.flac',dtype='float32')[0],json.load(open(f+'.json')))
def pauses(a,marks,F=240):   # a longer rest at every comma: .1 s more than the voice leaves by itself, at least .34 s, never stretched past .6 s
    q=_quiet_frames(a,F); e=np.sqrt((a[:len(a)//F*F].reshape(-1,F)**2).mean(1)); out=[]; cut=0
    for m,t in marks:
        at=min(int(t*100),len(q)-1)
        if at>len(q)-12 or at<5: continue   # the last mark of a piece: the gap between pieces does this
        i,n=_run_around(q,at,15); add=min(max(.34 if m==',' else .42,n/100+.1),.6)-n/100
        if add<=0: continue
        if n: c=(i+n//2)*F
        else: lo=max(1,at-8); c=(lo+int(e[lo:at+9].argmin()))*F   # run together: open a rest at the quietest spot, with soft edges
        if c<=cut: continue
        h=a[cut:c].copy(); w=min(360,len(h)); h[len(h)-w:]*=np.linspace(1,0,w)
        z=a[c:].copy(); w=min(240,len(z)); z[:w]*=np.linspace(0,1,w); a=np.concatenate([a[:c],z])
        out+=[h,np.zeros(int(add*24000),np.float32)]; cut=c
    return np.concatenate(out+[a[cut:]]).astype(np.float32)
os.makedirs(R+'/raw',exist_ok=True)
def used(segs):   # the voice settings a page depends on
    w={v for s in segs for v,_ in s}; return {v:MORE[v] for v in sorted(w&set(MORE))} if w&set(MORE) else VOICES
def clip(parts,out,gap=.38,segs=None):
    OUT[0]=out
    k=CA+hashlib.sha1(json.dumps(([PAUSE] if segs or any(re.search('[,;:—…]',(sound(p) or say(p))[:-1]) for p in parts) else [])+[[sound(p) or say(p) for p in parts],gap]+[pace(p) for p in parts if pace(p)!=.9]+([segs,used(segs)]+(['raised 2'] if any({**VOICES,**MORE}[v][0]>0 for s in segs for v,_ in s) else []) if segs else [])).encode()).hexdigest()
    if not os.path.exists(k+'.json'):
        at=make(parts,k+'.mp3',gap,segs); json.dump(at,open(k+'.json','w'))
    shutil.copy(k+'.mp3',out); return json.load(open(k+'.json'))
def make(parts,out,gap,segs=None):
    rate='32k' if re.search('/(oz|pooh)-',OUT[0]) else '48k'   # long books: smaller files
    at=[];buf=[];n=0
    for i,p in enumerate(parts):
        if segs and any(w!='narrator' for w,_ in segs[i]):
            c=[]; sr=24000
            for w,t in segs[i]:
                st,v={**VOICES,**MORE}[w]; v=min(v,pace(p)) if st<=0 else min(v,pace(p),.9); a=spoken(fix(p,TK.phonemize(say(t),'en-us')),v)
                c+=[np.clip(shift(a,st),-1,1),np.zeros(int(sr*(.3 if re.search('[,;:—][”’"]*$',t.strip()) else .2)),np.float32)]
            a=np.concatenate(c[:-1]).astype(np.float32)
        else: sr=24000; a=spoken(sound(p) or TK.phonemize(say(p),'en-us'),pace(p))
        at.append(round(n/sr,2))
        g=np.zeros(int(sr*gap),dtype=np.float32); buf+=[a,g]; n+=len(a)+len(g)
    sf.write(f'/tmp/c{os.getpid()}.wav',np.concatenate(buf),sr)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/c{os.getpid()}.wav','-b:a',rate,'-ac','1',out],check=True); return at
lst=[]
for f in sorted(glob.glob(R+'/spec/*.txt')):
    if AUD and only and os.path.basename(f)[:-4] not in only: continue
    L=open(f,encoding='utf-8').read().strip().split('\n'); m={}; pages=[]; quiz=[]
    for l in L:
        if l[0]=='@': pages.append({'src':l[1:],'p':[]})
        elif l[0]=='!': pages.append({'src':l[1:],'p':[],'credit':1})   # who made the book: shown, never read aloud
        elif l[0]=='?':
            a,b,c=[x.strip() for x in l[1:].split('|')]; quiz.append({'q':curl(a),'a':[],'look':b,'slot':int(c)})
        elif quiz: quiz[-1]['a'].append(curl(l))
        elif pages: pages[-1]['p'].append(l)
        else: k,v=l.split(': ',1); m[k]=v
    # every page must match the original book, in order, with nothing left out
    raw=subprocess.run(['python3','-I','/home/user/scripts/dump.py',f"{R}/src/{m['src']}/b.html"],capture_output=True,text=True).stdout
    S=norm(re.sub(r'\[[^\]]*\]','',raw)); pos=None
    for i,p in enumerate([] if 'laid' in m or 'edited' in m else pages):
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
    B={'id':m['id'],'title':m['title'],'by':m['by'],'year':m['year'],**({'set':m['set'],'n':int(m['chapter'])} if 'set' in m else {}),'pages':[],'quiz':[]}
    seen={}
    do=AUD and (not only or m['id'] in only)
    wf='/home/user/scripts/who/'+m['id'].split('-')[0]+'.txt'; spk=None   # who/<book>.txt: the speaker of every quoted piece, in order
    if os.path.exists(wf): spk=iter([l.split()[1] for l in open(wf,encoding='utf-8').read().split('# '+m['id']+'\n')[1].split('\n# ')[0].strip().split('\n')])
    bc=None if spk else book_cast(m['id'])
    if bc: n=[0]; spk=(lambda d,w: ((n.__setitem__(0,n[0]+1),w.pop(n[0],d))[1] for _ in iter(int,1)))(*bc)
    for i,p in enumerate(pages):
        text=[[curl(x)] if 'credit' in p else sents(curl(x)) for x in p['p']]; a=f'p{i+1}.mp3'
        if 'credit' in p: B['pages'].append({'img':p['src'],'text':text,'credit':1}); continue
        seen.setdefault(p['src'],[]).append(i)
        segs=None
        if spk:
            segs=[]
            for x in text:
                cast.open=False; segs+=[cast(s,spk) for s in x]
            if all(w=='narrator' for s in segs for w,_ in s): segs=None
        at=clip([s for x in text for s in x],f'{o}/{a}',segs=segs) if do else []
        B['pages'].append({'img':p['src'].rsplit('.',1)[0]+'.jpg','text':text,'audio':a,'at':at})
    if bc and bc[1]: print('CHECK voices left over',m['id'],bc[1])
    if spk and not bc and next(spk,None): print('CHECK speakers left over',m['id'])
    for i,q in enumerate(quiz):
        s,_,k=q['look'].partition(':'); order=[1,2]; order.insert(q['slot'],0)
        if do: clip([q['q']]+[q['a'][n]+'.' for n in order],f'{o}/q{i+1}.mp3',.6)
        B['quiz'].append({'q':q['q'],'a':q['a'],'slot':q['slot'],'page':seen[s][int(k or 1)-1]})
    if not AUD or not do:
        old=o+'/book.json'
        if os.path.exists(old):
            O=json.load(open(old))
            for a,b in zip(B['pages'],O['pages']):
                if a['text']==b['text'] and 'at' in b: a['at']=b['at']
    json.dump(B,open(o+'/book.json','w'),ensure_ascii=False)
    w=sum(len(' '.join(p['p']).split()) for p in pages if 'credit' not in p); print(m['id'],len(pages),'pages',w,'words')
    use={'book.json','cover.jpg','q1.mp3','q2.mp3','q3.mp3'}|{p[k] for p in B['pages'] for k in('img','audio') if k in p}
    for x in set(os.listdir(o))-use: os.remove(o+'/'+x)
    h=hashlib.sha1()
    for x in sorted(os.listdir(o)): h.update(open(o+'/'+x,'rb').read())
    lst.append({'v':h.hexdigest()[:10],'id':m['id'],'title':m['title'],'by':m['by'],'pages':len(pages),'words':w,**({'set':m['set'],'n':int(m['chapter'])} if 'set' in m else {})})
if AUD and only: sys.exit()
lst.sort(key=lambda b:b['words']); json.dump(lst,open(R+'/app/books/list.json','w'),ensure_ascii=False)
