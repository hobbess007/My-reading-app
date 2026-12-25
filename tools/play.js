const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const s=spawn('python3',['-m','http.server','8124','-d','/home/user/reader/app'],{stdio:'ignore'});await new Promise(r=>setTimeout(r,800));
const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required']});const p=await b.newPage({viewport:{width:1280,height:800}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8124/');await p.waitForSelector('.book');await p.mouse.click(640,60);await p.waitForTimeout(500);console.log('music on shelf',await p.evaluate(()=>!song.paused&&song.volume));
await p.click('[data-id=millions-of-cats]');await p.waitForTimeout(400);console.log('music in book',await p.evaluate(()=>!song.paused),'voice before press',await p.evaluate(()=>!player.paused));
await p.click('#next');await p.click('#listen');for(let i=0;i<4;i++){await p.waitForTimeout(2200);console.log(await p.evaluate(()=>[player.currentTime.toFixed(1),document.querySelector('.now')?.textContent]))}
await p.screenshot({path:'/tmp/now.png'});await p.click('#next');console.log('stops on turn',await p.evaluate(()=>player.paused));
// offline
await p.evaluate(()=>navigator.serviceWorker.register('sw.js'));let n=0;for(let i=0;i<40;i++){await p.waitForTimeout(1000);const c=await p.evaluate(async()=>(await(await caches.open('my-story-shelf-books-1')).keys()).length);if(c&&c===n)break;n=c}console.log('saved',await p.evaluate(async()=>(await(await caches.open('my-story-shelf-books-1')).keys()).length));s.kill();await p.waitForTimeout(300);
await p.reload();await p.waitForSelector('.book');console.log('page after reopen',await p.textContent('.mark'));await p.click('[data-id=three-little-pigs]');await p.click('#listen');await p.waitForTimeout(1500);console.log('offline voice',await p.evaluate(()=>[player.currentTime,pic.naturalWidth]));await b.close()})()
