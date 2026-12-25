const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const R='/home/user/reader/app';const T={html:'text/html',js:'text/javascript',css:'text/css',json:'application/json',jpg:'image/jpeg',mp3:'audio/mpeg',woff2:'font/woff2'};
const s=http.createServer((q,r)=>{const f=path.join(R,q.url==='/'?'index.html':decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':T[f.split('.').pop()]||'',});r.end(d)})}).listen(8123);
(async()=>{const b=await chromium.launch();const go=async(n,w,h)=>{const p=await b.newPage({viewport:{width:w,height:h}});p.on('pageerror',e=>console.log(n,'ERR',e.message));
 await p.goto('http://localhost:8123/');await p.waitForSelector('.book');await p.waitForTimeout(400);await p.screenshot({path:`/tmp/${n}-shelf.png`});
 await p.click('[data-id=peter-rabbit]');await p.waitForTimeout(400);for(let i=0;i<11;i++)await p.click('#next');await p.waitForTimeout(300);await p.screenshot({path:`/tmp/${n}-read.png`});
 // overflow check on every page of every book
 const bad=await p.evaluate(async()=>{const o=[];for(const l of list){book=await(await fetch(`books/${l.id}/book.json`)).json();for(page=0;page<book.pages.length;page++){draw();const t=document.getElementById('text');o.push([t.scrollHeight>t.clientHeight+1,parseFloat(t.style.fontSize),l.id,page+1])}}return {n:o.length,over:o.filter(x=>x[0]).length,min:o.sort((a,b)=>a[1]-b[1]).slice(0,3)}});console.log(n,JSON.stringify(bad));
 await p.evaluate(()=>{book=null});await p.click('#home');await p.click('[data-id=two-bad-mice]');await p.waitForTimeout(200);await p.evaluate(()=>startQuiz());
 await p.click('.ans button[data-n="1"]');await p.screenshot({path:`/tmp/${n}-quiz.png`});await p.click('#say button');await p.waitForTimeout(200);console.log(await p.textContent('#num'));await p.screenshot({path:`/tmp/${n}-look.png`});await p.click('#back');
 for(let i=0;i<3;i++){await p.click('.ans button[data-n="0"]');await p.click('#say button')}await p.waitForTimeout(1200);await p.screenshot({path:`/tmp/${n}-done.png`});await p.click('#say button');console.log(n,await p.textContent('#total'));await p.close()};
 const all={land:[1280,800],port:[800,1280],phone:[390,844],side:[844,390]};
 for(const k of (process.argv[2]||'land,port,phone,side').split(','))await go(k,...all[k]);await b.close();s.close()})();
