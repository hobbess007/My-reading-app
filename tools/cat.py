import sys,re,subprocess,os
for i in open('/home/user/reader/cat/ids').read().split():
    f=f'/home/user/reader/cat/{i}.html'; h=open(f,encoding='utf-8',errors='replace').read()
    t=re.search(r'<title>(.*?)</title>',h,re.S); r=subprocess.run(['python3','-I','/home/user/scripts/dump.py',f],capture_output=True,text=True).stdout
    au=re.search(r'dc.creator" content="([^"]*)',h)
    y=re.findall(r'\b(18\d\d|19[0-3]\d)\b',r[:3000]); im=len(re.findall(r'^\[\S+\.(?:jpg|png|gif)\]',r,re.M)); w=len(re.sub(r'\[[^\]]*\]','',r).split())
    print(i,'|',' '.join(t.group(1).split())[:70] if t else h[:60],'|',w,'w',im,'img',sorted(set(y))[:4],'c' if 'opyrighted' in h[:3000] else '')
