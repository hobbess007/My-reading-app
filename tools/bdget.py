# page pictures of Book Dash books that only exist as pictures -> src/<id>/img/pN.jpg
import re,subprocess,os,concurrent.futures as c
J=[]
for s in "foxy-joxy-plays-a-trick tigs-world small-birds-big-adventure the-pumpkin-chase the-things-that-really-matter".split():
    h=open('/tmp/bk/bdp/'+s).read(); o=f'/home/user/reader/src/{s}/img/'; os.makedirs(o,exist_ok=True); D={}
    for u in set(re.findall(r'https://bookdash.org/wp-content/uploads/[^"\s,]+?\.jpg',h)):
        m=re.search(r'_(?:page[_-]?(\d+)|cover)(?:-\d)?(?:-scaled)?\.jpg$',u)
        if m and 'sasl' not in u: D.setdefault('p'+str(int(m[1])) if m[1] else 'cover',u)
    print(s,sorted(D,key=lambda x:(len(x),x)),sorted(set(re.findall(r'href="([^"]*)"[^>]*>\s*(?:<[^>]+>\s*)*(?:Read this|Download)',h)))[:6])
    J+=[(u,o+k+'.jpg') for k,u in D.items()]
def g(j): subprocess.run(['curl','-sL','-m','50',j[0],'-o',j[1]])
with c.ThreadPoolExecutor(6) as e: list(e.map(g,J))
