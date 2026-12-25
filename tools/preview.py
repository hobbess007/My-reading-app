# app/ -> preview/ : same app, but each book is one file, for the private test page
# preview.py OUTDIR id-prefix ... packs only those books (one test page can hold about 250 MB)
import json,base64,glob,os,shutil,sys
R='/home/user/reader/'; A=R+'app/'; P=R+(sys.argv[1] if len(sys.argv)>1 else 'preview')+'/'; keep=tuple(sys.argv[2:]) or ('',)
shutil.rmtree(P,ignore_errors=True); os.makedirs(P+'packs'); 
for d in('fonts','audio'): shutil.copytree(A+d,P+d)
for f in('style.css','app.js','icon-192.png'): shutil.copy(A+f,P+f)
os.makedirs(P+'books'); json.dump([b for b in json.load(open(A+'books/list.json')) if b['id'].startswith(keep)],open(P+'books/list.json','w'),ensure_ascii=False)
for d in glob.glob(A+'books/*/'):
    i=d.split('/')[-2]
    if not i.startswith(keep): continue
    os.makedirs(P+'books/'+i); shutil.copy(d+'cover.jpg',P+'books/'+i)
    # pictures and text go in the json; voice clips are joined into one mp3 and cut apart again by position
    fs=sorted(os.listdir(d)); clips=[f for f in fs if f.endswith('.mp3')]; cuts={}; at=0
    with open(P+f'packs/{i}.mp3','wb') as out:
        for f in clips: at0=at; at+=out.write(open(d+f,'rb').read()); cuts[f]=[at0,at]
    pack={f:base64.b64encode(open(d+f,'rb').read()).decode() for f in fs if f not in cuts}
    json.dump({'cuts':cuts,'files':pack},open(P+f'packs/{i}.json','w'))
h=open(A+'index.html').read().replace('<link rel="manifest" href="manifest.webmanifest">\n','').replace('<script src="app.js"></script>','<script src="app.js"></script>\n<script src="preview.js"></script>')
open(P+'index.html','w').write(h)
open(P+'preview.js','w').write('''// Test page only: each book comes as one pair of packed files, opened on first use.
const packs = {};
load = async id => {
  if (!packs[id]){
    const mark = document.querySelector(`[data-id="${id}"] strong`), name = mark?.textContent;
    if (mark) mark.textContent = 'Opening...';
    try {
      const [pack, voice] = await Promise.all([
        fetch(`packs/${id}.json`).then(r => r.json()), fetch(`packs/${id}.mp3`).then(r => r.blob())]), out = {};
      for (const f in pack.files){
        const bytes = Uint8Array.from(atob(pack.files[f]), c => c.charCodeAt(0));
        out[f] = f === 'book.json' ? JSON.parse(new TextDecoder().decode(bytes)) : URL.createObjectURL(new Blob([bytes], { type: 'image/jpeg' }));
      }
      for (const f in pack.cuts) out[f] = URL.createObjectURL(voice.slice(...pack.cuts[f], 'audio/mpeg'));
      packs[id] = out;
    } finally { if (mark) mark.textContent = name; }
  }
  return packs[id]['book.json'];
};
url = (id, f) => packs[id]?.[f] || `books/${id}/${f}`;
''')
