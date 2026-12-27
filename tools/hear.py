# listen to each corrected sentence with a model that writes down sounds: is it nearer the right sounds or the old wrong ones?
import json,sys,re,glob,subprocess,os
import numpy as np,torch
sys.argv=['x','--noaudio','zzz']+sys.argv[1:]
src=open('/home/user/scripts/build.py').read()
exec(src[src.index('import re,os'):src.index('if AUD:')]); exec(src[src.index('SAY={'):src.index('import hashlib')])
from transformers import Wav2Vec2ForCTC
torch.set_num_threads(4)
M=Wav2Vec2ForCTC.from_pretrained('/tmp/w2v').eval(); V={v:k for k,v in json.load(open('/tmp/w2v/vocab.json')).items()}
root=sys.argv[3]; ids=sys.argv[4:]
def heard(f,a,b):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ss',str(a),*(['-to',str(b)] if b else []),'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
    x=(x-x.mean())/(x.std()+1e-7)
    with torch.inference_mode(): o=M(torch.tensor(x)[None]).logits[0].argmax(-1).tolist()
    r=[];l=None
    for k in o:
        if k!=l and k>3: r.append(V[k])
        l=k
    return ''.join(r)
nm=lambda t:re.sub(r'[^\w]','',re.sub('[ˈˌː]','',t).replace('ɚ','ɚ').replace('ᵻ','ɪ').replace('ɐ','ə').replace('ɡ','ɡ').replace('g','ɡ'))
def d(a,b):
    D=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,D[0]=D[0],i
        for j,y in enumerate(b,1): p,D[j]=D[j],min(D[j]+1,D[j-1]+1,p+(x!=y))
    return D[-1]
import difflib
for id in ids:
    b=json.load(open(f'{root}/{id}/book.json')); N=json.load(open(f'/home/user/reader/app/books/{id}/book.json'))
    for i,p in enumerate(b['pages']):
        S=[s for x in p['text'] for s in x]
        for k,s in enumerate(S):
            new=sound(s)
            if not new: continue
            old=TK.phonemize(say(s),'en-us'); h=heard(f"{root}/{id}/p{i+1}.mp3",p['at'][k],p['at'][k+1] if k+1<len(S) else None)
            H,A,B=nm(h),nm(new),nm(old); x,y=d(H,A),d(H,B)
            # the bit that changed
            m=[(old[a:b_],new[c:e]) for t,a,b_,c,e in difflib.SequenceMatcher(None,old.split(),new.split(),False).get_opcodes() for a,b_,c,e in [(0,0,0,0)]] and [(' '.join(old.split()[a:b_]),' '.join(new.split()[c:e])) for t,a,b_,c,e in difflib.SequenceMatcher(None,old.split(),new.split(),False).get_opcodes() if t!='equal']
            print('OK ' if x<y else 'EVEN' if x==y else 'BAD',id,f'p{i+1}',m[:3],x,y,'heard:',h[:150],flush=True)
