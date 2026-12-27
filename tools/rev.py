# record a book's pages from the back, to share the work with a running build.py
import sys,json
id=sys.argv[1]; sys.argv=['x','zzz']; exec(open('/home/user/scripts/build.py').read().split('lst=[]')[0])
for l in reversed(json.load(open(f'{R}/app/books/{id}/book.json'))['pages']): clip([s for x in l['text'] for s in x],f'/tmp/rev-{id}.mp3')
