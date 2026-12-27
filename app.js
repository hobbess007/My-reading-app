// My Story Shelf: shelf -> reader -> three questions.
'use strict';
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');

// Saved on this device: bookmarks, stars and letter size.
const Store = {
  get(k, d){ try { return JSON.parse(localStorage.getItem('ss_' + k)) ?? d; } catch { return d; } },
  set(k, v){ try { localStorage.setItem('ss_' + k, JSON.stringify(v)); } catch {} }
};
const STAR = on => `<svg class="star ${on ? 'on' : ''}" viewBox="0 0 24 24"><path d="m12 1.800 3.100 6.600 7.200.9-5.300 5 1.400 7.200-6.400-3.600-6.400 3.600L7 14.300l-5.300-5 7.200-.9z"/></svg>`;
const SIZES = [26, 32, 38];
const LENGTHS = [['Quick stories', 900], ['Medium stories', 1500], ['Long stories', Infinity]];
let scrolled = {}, inside = '';   // inside = the chapter book whose chapters are on the shelf, or '' for every book
let marks = Store.get('marks', {}), stars = Store.get('stars', {}), size = Store.get('size', 1);
let list = [], book = null, page = 0, q = 0, got = 0, looking = false;

// Where a book's files live (the preview build replaces these two).
let url = (id, file) => `books/${id}/${file}`;
let load = async id => (await fetch(url(id, 'book.json'))).json();

function show(id){ for (const v of ['shelf', 'reader', 'quiz']) $(v).hidden = v !== id; music(); }

// ---- voice: only ever starts from a button press ----
const player = new Audio();
let onStop = null, frame = 0;
function hush(){ player.pause(); cancelAnimationFrame(frame); const f = onStop; onStop = null; if (f) f(); }
function play(src, stop, tick){
  hush(); onStop = stop; player.src = src;
  player.play().catch(hush);
  const step = () => { if (tick) tick(player.currentTime); frame = requestAnimationFrame(step); };
  step();
}
player.onended = hush;
document.addEventListener('visibilitychange', () => { if (document.hidden) hush(); });

// ---- menu music: quiet, only on the shelf ----
const song = new Audio('audio/menu.mp3'); song.loop = true; song.volume = .2;
let musicOn = Store.get('music', true);
function music(){
  $('music').classList.toggle('off', !musicOn);
  if (musicOn && !$('shelf').hidden && !document.hidden) song.play().catch(() => {}); else song.pause();
}
$('music').onclick = e => { e.stopPropagation(); musicOn = !musicOn; Store.set('music', musicOn); music(); };
document.addEventListener('click', () => { if (song.paused) music(); });   // browsers wait for the first tap
document.addEventListener('visibilitychange', music);

// ---- shelf ----
const chapters = set => list.filter(b => b.set === set).sort((a, b) => a.n - b.n);
const named = b => b.n ? `${b.n}. ${b.title}` : b.title;
function card(b, showSet){
  const m = marks[b.id], s = stars[b.id];
  return `<button class="book" data-id="${esc(b.id)}"><span class="cover"><img src="books/${b.id}/cover.jpg" alt="" loading="lazy">${m ? `<span class="mark">page ${m + 1}</span>` : ''}</span>
    <span class="plank"></span><strong>${esc(named(b))}</strong>${showSet && b.set ? `<em>${esc(b.set)}</em>` : ''}<small>${[1, 2, 3].map(i => STAR(s >= i)).join('')}&nbsp; ${b.pages} pages</small></button>`;
}
// A chapter book is one card; opening it shows its chapters.
function setCard(set){
  const all = chapters(set), read = all.filter(b => b.id in stars).length;
  return `<button class="book" data-set="${esc(set)}"><span class="cover"><img src="books/${all[0].id}/cover.jpg" alt="" loading="lazy">${read ? `<span class="mark">${read} read</span>` : ''}</span>
    <span class="plank"></span><strong>${esc(set)}</strong><small>${all.length} chapters</small></button>`;
}
function shelf(){
  hush(); book = null; looking = false; $('back')?.remove(); show('shelf');
  const sum = Object.values(stars).reduce((a, b) => a + b, 0);
  $('total').innerHTML = STAR(true) + sum;
  $('title').textContent = inside || 'My Story Shelf'; $('up').hidden = !inside;
  let rows;
  if (inside) rows = [['Chapters', chapters(inside).map(b => card(b))]];
  else {
    // Started books first, then chapter books, then every short book by how much there is to read.
    const short = list.filter(b => !b.set), sets = [...new Set(list.map(b => b.set).filter(Boolean))];
    rows = [['Keep reading', list.filter(b => marks[b.id]).map(b => card(b, true))], ['Chapter books', sets.map(setCard)]];
    LENGTHS.forEach(([name, max], i) => rows.push([name, short.filter(b => b.words < max && b.words >= (LENGTHS[i - 1]?.[1] || 0)).map(b => card(b))]));
  }
  $('books').innerHTML = rows.filter(r => r[1].length).map(([name, l]) => `<h2>${name}</h2><div class="row">${l.join('')}</div>`).join('');
  $('shelf').scrollTop = scrolled[inside] || 0; showSaved();
}
function goTo(set){ scrolled[inside] = $('shelf').scrollTop; inside = set; shelf(); }
$('up').onclick = () => goTo('');
$('books').onclick = async e => {
  const b = e.target.closest('.book'); if (!b) return;
  if (b.dataset.set) return goTo(b.dataset.set);
  scrolled[inside] = $('shelf').scrollTop;
  b.classList.add('opening');
  await openBook(b.dataset.id, 'shelf');
  b.classList.remove('opening');
};
// Open a book at its bookmark, unless the reader has left the screen it was asked for on.
async function openBook(id, from){
  // A book that isn't on the tablet yet needs the internet, which Samsung Kids can leave hanging: don't wait for ever.
  const late = saved && !saved.has(id) ? new Promise((_, no) => setTimeout(no, 8000)) : new Promise(() => {});
  let b;
  try { b = await Promise.race([load(id), late]); }
  catch { return tell('This book isn’t on the tablet yet. Pick another one!'); }
  if ($(from).hidden) return;
  book = b; inside = book.set || '';
  page = Math.min(marks[book.id] || 0, book.pages.length - 1);
  $('rtitle').textContent = named(book); show('reader'); draw();
}

// ---- reader ----
function draw(){
  hush();
  const p = book.pages[page];
  $('pic').src = url(book.id, p.img);
  $('text').innerHTML = p.text.map(par => '<p>' + par.map(s => `<span>${esc(s)}</span>`).join(' ') + '</p>').join('');
  $('listen').hidden = !p.audio; $('text').classList.toggle('credit', !p.audio);   // the page of credits is not read aloud
  $('prev').disabled = page === 0;
  $('bar').style.width = (page + 1) / book.pages.length * 100 + '%';
  $('num').textContent = `${page + 1} of ${book.pages.length}`;
  if (!looking){ marks[book.id] = page; Store.set('marks', marks); }
  const nxt = book.pages[page + 1]; if (nxt) new Image().src = url(book.id, nxt.img);
  fit();
}
// Use the chosen letter size, and only go smaller when a page would not fit.
function fit(){
  const t = $('text'); let px = t.classList.contains('credit') ? 22 : SIZES[size]; if (Math.min(innerWidth, innerHeight) < 520) px *= .78;
  t.style.fontSize = px + 'px';
  while (t.scrollHeight > t.clientHeight + 1 && px > 15){ px -= 1; t.style.fontSize = px + 'px'; }
  t.scrollTop = 0;
}
addEventListener('resize', () => { if (!$('reader').hidden) fit(); });
document.fonts?.ready.then(() => { if (!$('reader').hidden) fit(); });
function turn(d){
  if (looking) return;
  if (page + d >= book.pages.length) return startQuiz();
  if (page + d >= 0){ page += d; draw(); }
}
$('next').onclick = () => turn(1);
$('prev').onclick = () => turn(-1);
$('home').onclick = $('qhome').onclick = shelf;
$('size').onclick = () => { size = (size + 1) % SIZES.length; Store.set('size', size); fit(); };
$('listen').onclick = () => {
  if ($('listen').classList.contains('on')) return hush();
  const p = book.pages[page], spans = [...$('text').querySelectorAll('span')];
  play(url(book.id, p.audio), () => {
    $('listen').classList.remove('on'); $('listen').lastChild.textContent = 'Read to me';
    spans.forEach(s => s.classList.remove('now'));
  }, t => spans.forEach((s, i) => s.classList.toggle('now', t >= p.at[i] && t < (p.at[i + 1] ?? 1e9))));
  $('listen').classList.add('on'); $('listen').lastChild.textContent = 'Stop';
};
let x0 = null;
$('spread').addEventListener('pointerdown', e => { x0 = e.clientX; });
$('spread').addEventListener('pointerup', e => { const d = e.clientX - x0; if (x0 !== null && Math.abs(d) > 70) turn(d < 0 ? 1 : -1); x0 = null; });
$('spread').style.touchAction = 'pan-y';
addEventListener('keydown', e => { if (!$('reader').hidden){ if (e.key === 'ArrowRight') turn(1); if (e.key === 'ArrowLeft') turn(-1); } });

// ---- three questions ----
let missed = false, order = [];
function startQuiz(){ q = 0; got = 0; missed = false; order = []; ask(); }
function ask(){
  hush(); show('quiz'); $('qlisten').hidden = false;
  const it = book.quiz[q];
  $('qcount').textContent = `Question ${q + 1} of 3`;
  // the right answer is written first in the file, "slot" says where it is shown
  order = [1, 2]; order.splice(it.slot, 0, 0);
  $('qbody').innerHTML = `<img id="qpic" src="books/${book.id}/cover.jpg" alt=""><h3>${esc(it.q)}</h3><div class="ans">${order.map((n, i) => `<button data-n="${n}" data-l="${'ABC'[i]}">${esc(it.a[n])}</button>`).join('')}</div><div id="say"></div>`;
}
$('qlisten').onclick = () => { if (!player.paused) return hush(); play(url(book.id, `q${q + 1}.mp3`)); };
$('qbody').onclick = e => {
  const b = e.target.closest('.ans button'); if (!b || b.disabled) return;
  hush();
  if (b.dataset.n === '0'){
    if (!missed) got++;
    b.classList.add('yes'); $('qbody').querySelectorAll('.ans button').forEach(x => x.disabled = true);
    $('say').innerHTML = `<span>${missed ? 'You found it!' : 'That’s right!'}</span><button class="big">${q < 2 ? 'Next question' : 'See my stars'}</button>`;
    $('say').querySelector('button').onclick = () => { missed = false; if (++q < 3) ask(); else done(); };
  } else {
    missed = true; b.classList.add('no'); b.disabled = true;
    $('say').innerHTML = `<span>Not quite. Try again, or</span><button class="big alt">Look in the story</button>`;
    $('say').querySelector('button').onclick = look;
  }
};
// Jump to the page that holds the answer, then come back to the same question.
function look(){
  looking = true; page = book.quiz[q].page; show('reader'); draw();
  $('prev').disabled = $('next').disabled = true;
  const b = document.createElement('button'); b.id = 'back'; b.className = 'big'; b.textContent = 'Back to the question';
  b.onclick = () => { b.remove(); looking = false; $('next').disabled = false; ask(); };
  document.body.append(b);
}
function done(){
  const best = Math.max(stars[book.id] || 0, got); stars[book.id] = best; Store.set('stars', stars);
  delete marks[book.id]; Store.set('marks', marks);
  $('qcount').textContent = 'The end'; $('qlisten').hidden = true;
  const next = book.set && chapters(book.set).find(b => b.n === book.n + 1), thing = book.set ? 'chapter' : 'book';
  $('qbody').innerHTML = `<h3>${book.set && !next ? 'You finished the whole book!' : got === 3 ? 'You remembered everything!' : got ? 'Good reading!' : `You finished the ${thing}!`}</h3><div class="stars">${[1, 2, 3].map(i => STAR(got >= i)).join('')}</div><div id="say"><button class="big">${next ? 'Next chapter' : 'Pick another book'}</button><button class="big alt">Read it again</button></div>`;
  const [a, b] = $('say').querySelectorAll('button');
  a.onclick = () => { if (next) return openBook(next.id, 'quiz'); inside = ''; shelf(); }; b.onclick = () => { page = 0; show('reader'); draw(); };
}

// ---- books kept on this tablet ----
// saved = books that can be read without internet; null means we can't tell (the test page), so nothing is marked.
const SHELF = 'my-story-shelf-books-1', live = 'serviceWorker' in navigator && location.hostname.endsWith('github.io');
let saved = null, left = 0, stuck = false, saving = false;

function tell(words){
  $('tell').textContent = words; $('tell').hidden = false;
  clearTimeout(tell.t); tell.t = setTimeout(() => { $('tell').hidden = true; }, 5000);
}
function showSaved(){
  if (!saved) return;
  for (const b of $('books').querySelectorAll('[data-id]')) b.classList.toggle('wait', !saved.has(b.dataset.id));
  $('saving').hidden = !left;
  $('saving').textContent = `${list.length - left} of ${list.length} stories are saved on this tablet. ` +
    (stuck ? 'For the rest, open this app outside Samsung Kids, on Wi-Fi.' : 'Saving the rest now. Keep this app open.');
}
// Download one file completely, or give up after 30 seconds. "missing" means the site answered but had no such file.
async function grab(u){
  const stop = new AbortController(), t = setTimeout(() => stop.abort(), 30000);
  try {
    const r = await fetch(u, { cache: 'reload', signal: stop.signal });
    if (!r.ok) throw 'missing';
    return new Response(await r.blob(), { headers: { 'Content-Type': r.headers.get('Content-Type') || '' } });
  } finally { clearTimeout(t); }
}
// Save every book, starting with books already begun. It carries on where it left off the next time.
// A book is saved again only when its version changes, and the old copy stays until the new one can be reached.
async function saveBooks(){
  if (saving) return; saving = true;
  try {
    const c = await caches.open(SHELF), todo = [];
    saved = new Set();
    for (const b of list){
      const done = await c.match(`books/${b.id}/saved`);
      if (done) saved.add(b.id);
      if (!done || await done.text() !== b.v) todo.push(b);
    }
    left = todo.length; stuck = !!left && stuck; showSaved();
    todo.sort((x, y) => !!marks[y.id] - !!marks[x.id]);
    for (const b of todo) try {
      await saveBook(c, b); saved.add(b.id); left--; stuck = false; showSaved();
    } catch (e) { if (e !== 'missing'){ stuck = true; break; } }   // one missing file must not hold up the other books
  } catch {}
  saving = false; if (left){ stuck = true; setTimeout(saveBooks, 60000); }
  showSaved();
}
async function saveBook(c, b){
  const dir = `books/${b.id}/`, res = await grab(dir + 'book.json'), data = await res.clone().json();
  const files = new Set(['cover.jpg', 'q1.mp3', 'q2.mp3', 'q3.mp3']);
  for (const p of data.pages){ files.add(p.img); if (p.audio) files.add(p.audio); }
  const from = await c.match(dir + 'saving');
  if (!from || await from.text() !== b.v){
    saved.delete(b.id); showSaved();
    for (const k of await c.keys()) if (k.url.includes(`/books/${b.id}/`)) await c.delete(k);
    await c.put(dir + 'saving', new Response(b.v));
  }
  const queue = [...files];
  await Promise.all([1, 2, 3, 4].map(async () => {
    for (let f; f = queue.shift();) if (!await c.match(dir + f)) await c.put(dir + f, await grab(dir + f));
  }));
  await c.put(dir + 'book.json', res); await c.put(dir + 'saved', new Response(b.v));
}

fetch('books/list.json').then(r => r.json()).then(l => { list = l.sort((a, b) => (a.n || 0) - (b.n || 0)); shelf(); if (live) saveBooks(); });
try { navigator.storage?.persist?.(); } catch {}
if (live) navigator.serviceWorker.register('sw.js').catch(() => {});

// Chrome says when the app can be installed; show a button then, because its own menu doesn't always list it.
let offer = null;
addEventListener('beforeinstallprompt', e => { e.preventDefault(); offer = e; $('install').hidden = false; });
addEventListener('appinstalled', () => { $('install').hidden = true; });
$('install').onclick = () => { $('install').hidden = true; offer?.prompt(); offer = null; };
