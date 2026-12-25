# swap thumbnails for the full-size pictures the thumbnails link to
import re,glob,subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
R='/home/user/reader/'; jobs=[]
use={}
for f in glob.glob(R+'spec/*.txt'):
    t=open(f).read(); src=re.search(r'^src: (\d+)',t,re.M)[1]; use.setdefault(src,set()).update(re.findall(r'^(?:@|cover: )(\S+)',t,re.M))
for src,u in use.items():
    h=open(f'{R}cat/{src}.html',errors='ignore').read() if os.path.exists(f'{R}cat/{src}.html') else ''
    for a,b in re.findall(r'<a[^>]*href="(images/[^"]+)"[^>]*>\s*<img[^>]*?src="images/([^"]+)"',h,re.S):
        if b in u and a!='images/'+b: jobs.append((src,a,b))
print(len(jobs))
def go(j):
    src,a,b=j; o=f'{R}src/{src}/img/{b}'
    if os.path.exists(o+'.big'): return
    r=subprocess.run(['curl','-sfL','--retry','3','-o',o+'.part',f'https://www.gutenberg.org/cache/epub/{src}/{a}'])
    if r.returncode==0: 
        from PIL import Image
        try:
            if Image.open(o+'.part').size[0]>=Image.open(o).size[0]: os.replace(o+'.part',o)
            open(o+'.big','w')
        except Exception as e: print('bad',j,e)
    else: print('fail',j)
with ThreadPoolExecutor(4) as e: list(e.map(go,jobs))
