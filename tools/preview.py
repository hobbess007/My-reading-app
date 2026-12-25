# app/ -> preview/ : same app, but each book is one file, for the private test page
import json,base64,glob,os,shutil
R='/home/user/reader/'; A=R+'app/'; P=R+'preview/'
shutil.rmtree(P); os.makedirs(P+'packs'); 
for d in('fonts','audio'): shutil.copytree(A+d,P+d)
for f in('style.css','app.js','icon-192.png'): shutil.copy(A+f,P+f)
os.makedirs(P+'books'); shutil.copy(A+'books/list.json',P+'books/')
for d in glob.glob(A+'books/*/'):
    i=d.split('/')[-2]; os.makedirs(P+'books/'+i); shutil.copy(d+'cover.jpg',P+'books/'+i)
    json.dump({f:base64.b64encode(open(d+f,'rb').read()).decode() for f in sorted(os.listdir(d))},open(P+f'packs/{i}.json','w'))
h=open(A+'index.html').read().replace('<link rel="manifest" href="manifest.webmanifest">\n','').replace('<script src="app.js"></script>','<script src="app.js"></script>\n<script src="preview.js"></script>')
open(P+'index.html','w').write(h)
open(P+'preview.js','w').write('''// Test page only: each book comes as one packed file, opened on first use.
const packs = {};
load = async id => {
  if (!packs[id]){
    const mark = document.querySelector(`[data-id="${id}"] strong`), name = mark?.textContent;
    if (mark) mark.textContent = 'Opening...';
    try {
      const raw = await (await fetch(`packs/${id}.json`)).json(), out = {};
      for (const f in raw){
        const bytes = Uint8Array.from(atob(raw[f]), c => c.charCodeAt(0));
        out[f] = f === 'book.json' ? JSON.parse(new TextDecoder().decode(bytes)) : URL.createObjectURL(new Blob([bytes], { type: f.endsWith('.mp3') ? 'audio/mpeg' : 'image/jpeg' }));
      }
      packs[id] = out;
    } finally { if (mark) mark.textContent = name; }
  }
  return packs[id]['book.json'];
};
url = (id, f) => packs[id]?.[f] || `books/${id}/${f}`;
''')
