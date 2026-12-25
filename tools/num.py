# numbered paragraph dump: "N text" and [image]
import sys,re,subprocess
i=sys.argv[1]; r=subprocess.run(['python3','-I','/home/user/scripts/dump.py',f'/home/user/reader/cat/{i}.html'],capture_output=True,text=True).stdout
r=re.sub(r'\[(Pg )?\d+\]','',r); n=0; out=[]
for l in r.split('\n')[1:]:
    l=l.strip()
    if not l: continue
    m=re.match(r'^\[(\S+\.(?:jpg|png|gif))\]$',l)
    if m: out.append('['+m.group(1)+']')
    else: n+=1; out.append(f'{n} {l}')
open(f'/home/user/reader/num/{i}.txt','w').write('\n'.join(out))
