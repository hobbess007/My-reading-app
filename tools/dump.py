import sys,re,html
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.o=[]; s.skip=0
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in('style','script','head'): s.skip+=1
        if t=='img': s.o.append(f"\n[{a.get('src')}]\n")
        if t in('p','h1','h2','h3','h4','div','br','tr'): s.o.append('\n')
    def handle_endtag(s,t):
        if t in('style','script','head'): s.skip-=1
        if t in('p','h1','h2','h3','div'): s.o.append('\n')
    def handle_data(s,d):
        if not s.skip: s.o.append(re.sub(r'\s+',' ',d))
t=open(sys.argv[1],encoding='utf-8').read(); p=P(); p.feed(t)
o=''.join(p.o); o=re.sub(r'\n\s*\n+','\n',o)
a=o.find('*** START'); b=o.find('*** END'); print(o[a:b])
