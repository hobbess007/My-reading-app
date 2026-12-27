# stress check: loudness+pitch of the vowel that should be stressed minus the other one, old recording vs new
import json,sys,re,subprocess,numpy as np,torch
from transformers import Wav2Vec2ForCTC
torch.set_num_threads(4)
M=Wav2Vec2ForCTC.from_pretrained('/tmp/w2v').eval(); V={v:k for k,v in json.load(open('/tmp/w2v/vocab.json')).items()}
W=[(r'Tabitha','(æ)b(ɪ|ə|ᵻ)θ',0),(r'\bgenteel','dʒ(ɛ)nt(iː)l',1),(r'forlorn','f(ɔː|oː|ɜː|oʊ)ɹ?l(oː|ɔː|oʊ)',1),(r'sateen','s(æ)t(iː)n',1),(r'underbrush','(ʌ)ndɚbɹ(ʌ)ʃ',0),(r'distribute','d(ɪ)stɹ(ɪ)b',1)]
def f0(x):
    x=x-x.mean(); c=np.correlate(x,x,'full')[len(x)-1:]; a=c[50:130]; k=a.argmax(); return 16000/(k+50) if c[0]>0 and a[k]>.3*c[0] else np.nan
for id in 'samuel-whiskers tom-kitten pie-and-the-patty-pan ginger-and-pickles house-that-jack-built velveteen-rabbit dinky-ducklings oz-21 little-red-hen'.split():
    R={}
    for tag,root in (('old','/home/user/my-reading-app/books'),('new','/home/user/reader/app/books')):
        b=json.load(open(f'{root}/{id}/book.json'))
        for i,p in enumerate(b['pages']):
            S=[s for x in p['text'] for s in x]
            for k,s in enumerate(S):
                for w,pat,st in W:
                    if not re.search(w,s): continue
                    a=p['at'][k]; e=['-to',str(p['at'][k+1])] if k+1<len(S) else []
                    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{root}/{id}/p{i+1}.mp3','-ss',str(a),*e,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
                    z=(x-x.mean())/(x.std()+1e-7)
                    with torch.inference_mode(): o=M(torch.tensor(z)[None]).logits[0].argmax(-1).tolist()
                    t='';at=[];l=None
                    for f,c in enumerate(o):
                        if c!=l and c>3: t+=V[c]; at+=[f]*len(V[c])
                        l=c
                    m=re.search(pat,t)
                    if not m: R.setdefault((i+1,k,w),{})[tag]=None; continue
                    q=[]
                    for g in (1,2):
                        c=at[m.start(g)]*320+200; y=x[max(0,c-400):c+1200]
                        q.append((10*np.log10((y**2).mean()+1e-9),f0(y)))
                    s1,s0=q[st],q[1-st]; R.setdefault((i+1,k,w),{})[tag]=(round(s1[0]-s0[0],1),round(12*np.log2(s1[1]/s0[1]),1))
    for k,v in R.items(): print(id,k,'old',v.get('old'),'new',v.get('new'),flush=True)
