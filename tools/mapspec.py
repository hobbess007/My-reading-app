# maps/*.txt + num/<src>.txt -> spec/<id>.txt : lays the original text out on pages without retyping it
import re,sys,glob
R='/home/user/reader/'
def sents(t):
    s=re.sub(r'\b(Mr|Mrs|Dr|St|T(?=\. W)|C(?=\. Rob)|P(?=\. Bear))\. ',r'\1.~',t); s=re.sub(r'^(\d+\.) ',r'\1~',s)
    return [x.replace('~',' ') for x in re.split(r'(?<=[.!?])\s+(?=["A-Z(])|(?<=[.!?]")\s+(?=["A-Z(])|(?<=[.!?]\))\s+(?=["A-Z(])',s)]
W=lambda t:len(t.split())
def rng(t):
    out=[]
    for x in re.split(r'[ ,]+',t.strip()):
        a,_,b=x.partition('-'); out+=range(int(a),int(b or a)+1)
    return out
LONG=PARA=0
def parts(s):   # 'long N' in a map: a sentence over N words is cut at commas into even pieces
    k=-(-W(s)//LONG) if LONG and W(s)>LONG else 1; w=s.split(' '); out=[]
    while k>1:
        g=len(w)/k; c=min((i for i in range(8,len(w)-8) if re.search(r'[,;:)]"?$|\.\.\.$',w[i-1])),key=lambda i:abs(i-g)-(6 if w[i-1][-1]==';' else 0))
        out.append(' '.join(w[:c])); w=w[c:]; k-=1
    return out+[' '.join(w)]
def pack(paras,mx):   # paras: list of text; verse has '/ ' line marks and stays whole
    pages=[[]];n=0
    X=lambda p:PARA*(1+p.count(' / '))   # 'para N' in a map: each new line counts as N words, so pages of short talk stay in large print
    total=sum(W(p)+X(p) for p in paras); k=max(1,-(-total//mx)); goal=total/k
    for p in paras:
        first=True
        for s in ([p] if ' / ' in p else [y for x in sents(p) for y in parts(x)]):
            w=W(s)+(X(p) if first else 0)
            if n and (n+w>mx*1.12 or (n+w/2>goal and len(pages)<k)): pages.append([]);n=0;first=True
            if first: pages[-1].append(s); first=False
            else: pages[-1][-1]+=' '+s
            n+=w
    if len(pages)>1 and sum(map(W,pages[-1]))<9: l=pages.pop(); pages[-1]+=l
    return pages
slot=0; only=sys.argv[1:]
for f in sorted(glob.glob(R+'maps/*.txt')):
  for b in open(f,encoding='utf-8').read().split('== ')[1:]:
    L=[l for l in b.strip().split('\n') if l.strip()]; id,src,title,by,year,cover=[x.strip() for x in L[0].split('|')]
    P={};imgs=[];cur=[];seq=[]
    for l in open(f'{R}num/{src}.txt',encoding='utf-8').read().split('\n'):
        l=l.strip()
        if re.match(r'\[[^ ]+\]$',l): seq.append(('i',l[1:-1].split('/')[-1])); continue
        m=re.match(r'(\d+) (.*)',l)
        if m:
            P[int(m[1])]=re.sub(r'\s+',' ',m[2].replace('“','"').replace('”','"').replace('’',"'").replace('‘',"'")).replace('——','—').replace('. . .','...').strip(); seq.append(('p',int(m[1])))
    names={n.rsplit('.',1)[0]:n for t,n in seq if t=='i'}
    LONG=PARA=0;mx=60;auto=body=None;verse=[];cuts={};skip=set();adds={};edited=False;quiz=[];head=[]
    for l in L[1:]:
        k,_,r=l.partition(' ')
        if k=='?': quiz.append([x.strip() for x in r.split('|')])
        elif k=='auto': auto=rng(r)
        elif k=='long': LONG=int(r)
        elif k=='para': PARA=int(r)
        elif k=='max': mx=int(r)
        elif k=='verse': verse=[x for x in r.split()]
        elif k=='skip': skip=set(rng(r))
        elif k=='decap':
            for n in P: P[n]=re.sub(r'^[A-Z]{2,}\b',lambda m:m[0].capitalize(),P[n])
        elif k=='number':
            for n in P: P[n]=re.sub(r'^\d\. ','',P[n])
        elif k=='rep': n,_,t=r.partition(': '); assert int(n) in P,l; P[int(n)]=t
        elif k=='dropimg': seq=[x for x in seq if not(x[0]=='i' and x[1].split('.')[0] in r.split())]
        elif k=='place':   # name@paragraph ...: say where each picture belongs instead of using the printed book's order
            at={}
            for x in r.split(): n,_,q=x.partition('@'); at.setdefault(int(q),[]).append(names[n])
            assert set(at)<=set(P),l
            seq=[y for t,n in seq if t=='p' for y in [('i',i) for i in at.get(n,[])]+[(t,n)]]
        elif k in('set','chapter'): head.append(f'{k}: {r}')
        elif k=='add': n,_,t=r.partition(': '); adds[int(n)]=t
        elif k=='glue':
            for n in reversed(rng(r)): P[n-1]+=' '+P.pop(n)
        elif k=='cut': n,_,t=r.partition(': '); n=int(n); i=P[n].index(t); cuts[f'{n}a']=P[n][:i].strip(); cuts[f'{n}b']=P[n][i:]
        elif k=='sub':
            n,_,t=r.partition(': '); a,b_=t.split(' => '); hit=0
            for q in (P if n=='*' else [int(n)]):
                if a in P[q]: P[q]=P[q].replace(a,b_,1 if n!='*' else -1); hit=1
            if not hit: print('NO SUB',id,l)
            if re.search('snatch|travellers|do no such|blackberry|motley|sprang out|ran from the house|running still',b_): edited=True
        else: body=l
    used=[]
    def get(t):
        out=[]
        for x in t.split(','):
            if x[0]=='v': r=[n for n in rng(x[1:]) if n in P]; used.extend(r); out.append(' / '.join(P[n] for n in r))
            elif x in cuts: used.append(int(x[:-1])); out.append(cuts[x])
            else:
                for n in rng(x):
                    if n in P and n not in skip: used.append(n); out.append(P[n])
        return out
    units=[]
    if auto:
        A=set(auto); V={rng(v)[0]:rng(v) for v in verse}; inV={n for v in V.values() for n in v}; pend=[];have=[];stale=False
        for t,n in seq:
            if t=='i':
                if have: units.append((pend,have)); pend=[];have=[]
                if stale: pend=[]; stale=False
                pend.append(n)
            elif n in A and n in P and n not in skip:
                used.append(n)
                if n in V: stale=False; have.append(' / '.join(P[q] for q in V[n] if q in P))
                elif n not in inV:
                    if n in adds: have.append(adds[n])
                    have.append(P[n])
            elif not have: stale=True
        if have: units.append((pend,have))
        last=None
        for i,(a,h) in enumerate(units):
            if not a: units[i]=(last,h)
            last=units[i][0]
        want=[n for n in auto if n in P]
    else:
        for u in body.split():
            a,_,t=u.partition(':'); units.append(([names[x] for x in a.split(',')],get(t)))
        want=[n for n in range(min(used),max(used)+1) if n in P]
    miss=[n for n in want if n not in used and n not in skip and not re.match(r'Audio content|[IVX]+\.$|\* \*',P[n])]
    if miss: print('MISSED',id,[(n,P[n][:50]) for n in miss])
    pages=[]
    for a,h in units:
        pk=pack(h,mx); 
        for i,p in enumerate(pk): pages.append((a[i*len(a)//len(pk)] if len(pk)>=len(a) else a[i],p))
    o=[f'id: {id}',f'src: {src}',f'title: {title}',f'by: {by}',f'year: {year}',f'cover: {names[cover]}','laid: yes']+head+(['edited: yes'] if edited else [])
    for a,p in pages: o+=['@'+a]+p
    if len(quiz)!=3: print('QUIZ',id,len(quiz))
    for q,ph,*an in quiz:
        hit=[i for i,(a,p) in enumerate(pages) if ph.lower() in ' '.join(p).replace(' / ',' ').lower()]
        if not hit: print('NO PHRASE',id,ph); continue
        i=hit[0]; k=sum(1 for a,_ in pages[:i+1] if a==pages[i][0]); assert len(an)==3,(id,q)
        o+=[f'? {q} | {pages[i][0]}:{k} | {slot%3}']+an; slot=slot+[1,1,2,1,2][slot%5]
    open(f'{R}spec/{id}.txt','w',encoding='utf-8').write('\n'.join(o)+'\n')
    ws=[sum(map(W,p)) for a,p in pages]; print(f'{id:30}{len(pages):4} pages {sum(ws):6} words, max {max(ws)}, min {min(ws)}')
