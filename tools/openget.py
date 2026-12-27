# StoryWeaver reader data (saved from the ordinary reader page) and Book Dash ebook pages -> open/<id>.json {title, pages:[[picture url, [paragraphs]]], credit text}
import json,glob,re,html,sys
O='/home/user/reader/open/'
def paras(h):
    h=re.sub(r'(?s)<(style|script).*?</\1>','',h); h=re.sub(r'(?i)<br\s*/?>|</p>|</div>|</h\d>','\n',h)
    t=html.unescape(re.sub('<[^>]+>','',h)).replace('\xa0',' ').replace('\xad','')
    return [x for x in (re.sub(r'\s+',' ',l).strip() for l in t.split('\n')) if x and not re.fullmatch(r'\d+/\d+|\W*',x)]
for f in sorted(glob.glob('/tmp/bk/st/*')):
    d=json.load(open(f))['data']; P=[];C=''
    for p in d['pages']:
        h=p['html']; u=[x for x in re.findall(r'https?://[^"\') ]+\.(?:jpg|png)',h,re.I)]; t=paras(h)
        if p['pageType'] in('StoryPage','FrontCoverPage'): P.append([sorted(set(u)),t])
        elif 'Attribution' in ' '.join(t): C+=' '.join(t)+'\n'
    id=re.sub(r'^\d+-','',f.split('/')[-1]); json.dump({'id':id,'pages':P,'credit':C},open(O+id+'.json','w'),ensure_ascii=False,indent=1)
for s in "a-fish-and-a-gift a-tiny-seed amazing-daisy searching-for-the-spirit-of-spring sizwes-smile the-elephant-in-the-room".split():
    h=open('/tmp/bk/gh/'+s).read(); a=re.split(r'<img[^>]*src="([^"]*?\d\d\.jpg)"[^>]*>',h); P=[]
    for i in range(1,len(a),2): P.append([['https://bookdash.github.io/bookdash-books/'+s+'/en/images/'+a[i].split('/')[-1]],paras(re.split(r'<img|class="copyright',a[i+1])[0])])
    c=re.search(r'Created by ([^\n<]+)',html.unescape(h)); json.dump({'id':s,'pages':P,'credit':c[1]},open(O+s+'.json','w'),ensure_ascii=False,indent=1)
