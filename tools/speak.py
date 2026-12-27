# Who says each quoted piece of a chapter book. python3 speak.py pooh  -> who/pooh.txt (first guess, then corrected by hand)
# One line per quoted piece: page.piece speaker | words. build.py reads the speaker for each piece in order.
import json,glob,re,sys
B='/home/user/reader/app/books/'
NAMES={'Pooh':'pooh','Winnie-the-Pooh':'pooh','Bear':'pooh','Piglet':'piglet','Eeyore':'eeyore','Rabbit':'rabbit','Owl':'owl','Kanga':'kanga','Roo':'roo','Christopher Robin':'robin'}
N='(?:Winnie-the-)?Pooh|Pooh Bear|Bear|Piglet|Eeyore|Rabbit|Owl|Kanga|Roo|Christopher Robin'
V=r'(?:said|asked|cried|called|shouted|whispered|squeaked|thought|answered|explained|went on|began|added|growled|sang|replied|announced|murmured|muttered|exclaimed|repeated|continued|grumbled|agreed|roared|wailed|sighed|panted|yawned|remarked)'
def pieces(s,q):   # [(quoted?, words)], and whether a quotation is still open at the end
    o=[];
    for x in re.split('([“”])',s):
        if x=='“': q=True
        elif x=='”': q=False
        elif re.search(r'\w|\?|!',x): o.append((q,x))
        elif o and x.strip(): o[-1]=(o[-1][0],o[-1][1]+x)
    return o,q
def walk(b):   # every sentence of the pages, with its pieces; a quotation left open runs on to the next sentence of the paragraph
    for i,p in enumerate(b['pages']):
        for par in p['text']:
            q=False
            for s in par:
                o,q=pieces(s,q); yield i,s,o,par
if __name__=='__main__':
    out=[]
    for f in sorted(glob.glob(B+sys.argv[1]+'-*/book.json')):
        b=json.load(open(f)); out.append('# '+b['id']); hist=['narrator','narrator']; last=None
        for i,s,o,par in walk(b):
            if par is not last:
                last=par; t=' '.join(par); un=re.sub('“[^”]*”?',' “” ',t)
                m=re.search(rf'“”[^“]*?\b{V} (?:\w+ )?({N})\b',un) or re.search(rf'“”\s*\b({N})\b [\w ]*?{V}',un) or re.search(rf'\b({N})\b[^.“]*(?:{V}|:)[^.“]*“”',un)
                qs='“' in t; who=None
                if m: who=NAMES.get(m[1].split(' Bear')[0],'?')
                elif qs: who='?'+next((h for h in hist[::-1] if h!=hist[-1]),'narrator')
                if qs and who.strip('?')!=hist[-1]: hist.append(who.strip('?'))
            for q,x in o:
                if q: out.append(f'{i+1} {who} | {' '.join(x.split())[:60]}'+('' if who[0]!='?' else '      <<'+re.sub(r'\s+',' ',re.sub('“[^”]*”?','“”',t))[:90]))
    open('/home/user/scripts/who.txt','w').write('\n'.join(out)+'\n'); print(len(out),sum('<<' in l for l in out))
