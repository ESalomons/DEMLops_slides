/* =========================================================
   DEM deck engine — shared by all weekly HTML presentations
   Keys: ←/→ navigate · O overview · S notes · P presenter view
         B blackout · L laser pointer · F fullscreen · Home/End
   Slide attributes:
     data-section="org|p1|p2|as"  agenda bar highlight
     data-notes="…"               speaker notes
     data-anim="dagrun" + data-seq on a .dag element  task-state animation
   Fragment attributes:
     .frag            hidden until revealed (.frag.dim = dimmed instead)
     data-f="2"       reveal order / group (same number = together)
     data-hl="sel"    while this is the latest step, add .lit to matching elements
   ========================================================= */
(() => {
  const params = new URLSearchParams(location.search);
  const MODE = params.has('presenter') ? 'presenter' : params.has('embed') ? 'embed' : 'main';
  document.body.classList.add(MODE);

  const AGENDA = window.DECK_AGENDA || [];
  const stage = document.getElementById('stage');
  const deck = document.getElementById('deck');
  const slides = [...deck.querySelectorAll('.slide')];

  // ---------- chrome ----------
  const el = (tag, attrs = {}, html = '') => { const e = document.createElement(tag); Object.assign(e, attrs); e.innerHTML = html; return e; };
  const notes = document.body.appendChild(el('div', { id: 'notes' }));
  const progress = document.body.appendChild(el('div', { id: 'progress' }));
  document.body.appendChild(el('div', { id: 'help' }, '← → navigate · O overview · S notes · P presenter · B blackout · L laser · F fullscreen'));
  document.body.appendChild(el('div', { id: 'black' }));
  const laser = deck.appendChild(el('div', { id: 'laser' }));

  // shared templates: <template id="tpl-x"> cloned into every .use-x
  document.querySelectorAll('template[id^="tpl-"]').forEach(t => {
    document.querySelectorAll('.use-' + t.id.slice(4)).forEach(dst => dst.appendChild(t.content.cloneNode(true)));
  });

  // brand logo slots: try svg, then png, else show a placeholder
  document.querySelectorAll('[data-brand-logo]').forEach(slot => {
    const tries = ['assets/saxion-logo.svg', 'assets/saxion-logo.png'];
    const img = new Image(); img.className = 'brand-logo'; img.alt = 'Saxion';
    let i = 0;
    img.onerror = () => { i++; if (i < tries.length) img.src = tries[i]; else slot.innerHTML = '<span class="brand-ph">Saxion logo → assets/saxion-logo.svg</span>'; };
    img.onload = () => slot.classList.add('has-logo');
    img.src = tries[0]; slot.appendChild(img);
  });

  slides.forEach((s, n) => {
    if (n > 0) s.appendChild(el('div', { className: 'pg' }, String(n + 1).padStart(2, '0') + ' / ' + slides.length));
    const sec = s.dataset.section;
    if (sec && AGENDA.length) {
      const bar = el('div', { className: 'agenda' });
      AGENDA.forEach(a => bar.appendChild(el('span', { className: a.id === sec ? 'on' : '' }, a.label)));
      s.appendChild(bar);
    }
    s.addEventListener('click', () => { if (document.body.classList.contains('overview')) { toggleOverview(); go(n, 0); } });
  });

  // ---------- fragments ----------
  function steps(s) {
    const fs = [...s.querySelectorAll('.frag')];
    const groups = new Map();
    fs.forEach((f, i) => { const k = f.dataset.f !== undefined ? Number(f.dataset.f) : i; if (!groups.has(k)) groups.set(k, []); groups.get(k).push(f); });
    return [...groups.keys()].sort((a, b) => a - b).map(k => groups.get(k));
  }
  function paint(s, n) {
    const st = steps(s);
    st.forEach((g, i) => g.forEach(f => f.classList.toggle('on', i < n)));
    s.querySelectorAll('.lit').forEach(e => e.classList.remove('lit'));
    if (n > 0) st[n - 1].forEach(f => { if (f.dataset.hl) s.querySelectorAll(f.dataset.hl).forEach(t => t.classList.add('lit')); });
  }

  // ---------- navigation ----------
  let cur = -1, frag = 0, timer = null;
  function fit() {
    const r = stage.getBoundingClientRect();
    const k = Math.min(r.width / 1600, r.height / 900);
    deck.style.transform = `translate(-50%,-50%) scale(${k})`;
  }
  function go(n, f, silent) {
    n = Math.max(0, Math.min(slides.length - 1, n));
    const s = slides[n], total = steps(s).length;
    f = f === 'all' ? total : Math.max(0, Math.min(total, f));
    if (n === cur && f === frag && !silent) return;
    if (n !== cur) { if (slides[cur]) slides[cur].classList.remove('active'); s.classList.add('active'); runAnim(s); }
    cur = n; frag = f;
    paint(s, frag);
    progress.style.width = ((cur + 1) / slides.length * 100) + '%';
    const t = s.dataset.notes;
    const nt = t ? t.replace(/</g, '&lt;').replace(/\n/g, '<br>') : '<span style="opacity:.5">No notes for this slide</span>';
    notes.innerHTML = '<b>Notes · slide ' + (cur + 1) + '</b><br>' + nt;
    if (MODE !== 'embed') history.replaceState(null, '', location.search + '#' + (cur + 1));
    if (MODE === 'presenter') updatePresenter();
    if (!silent && MODE !== 'embed') send({ type: 'go', cur, frag });
  }
  const next = () => { if (frag < steps(slides[cur]).length) go(cur, frag + 1); else go(cur + 1, 0); };
  const prev = () => { if (frag > 0) go(cur, frag - 1); else if (cur > 0) go(cur - 1, 'all'); };

  // ---------- task-state animation ----------
  const STATES = { q: 'queued', r: 'running', s: 'success', f: 'failed', u: 'upstream_failed', t: 'up_for_retry' };
  function runAnim(s) {
    clearInterval(timer);
    const dag = s.querySelector('[data-seq]');
    if (!dag) return;
    const tasks = [...dag.querySelectorAll('.task')];
    const seq = dag.dataset.seq.split(',');
    const caption = s.querySelector('[data-seq-caption]');
    const caps = caption ? caption.dataset.seqCaption.split('|') : [];
    let k = 0;
    const step = () => {
      const i = k % seq.length;
      [...seq[i]].forEach((c, j) => tasks[j] && (tasks[j].dataset.s = STATES[c]));
      if (caption && caps[i] !== undefined) caption.textContent = caps[i];
      k++;
    };
    step();
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches || dag.dataset.always) timer = setInterval(step, +(dag.dataset.ms || 1100));
  }

  // ---------- sync between main + presenter windows ----------
  let bc = null; try { bc = new BroadcastChannel('dem-deck'); } catch (e) {}
  let popup = null;
  function send(msg) {
    if (MODE === 'embed') return;
    try { bc && bc.postMessage(msg); } catch (e) {}
    try { if (popup && !popup.closed) popup.postMessage({ demDeck: msg }, '*'); } catch (e) {}
    try { if (window.opener) window.opener.postMessage({ demDeck: msg }, '*'); } catch (e) {}
  }
  function receive(msg) {
    if (!msg || MODE === 'embed') return;
    if (msg.type === 'go') go(msg.cur, msg.frag, true);
    else if (msg.type === 'black') { document.body.classList.toggle(MODE === 'presenter' ? 'remote-black' : 'blackout', msg.on); if (MODE === 'presenter') document.body.classList.toggle('blackout', msg.on); }
    else if (msg.type === 'laser') showLaser(msg.pos);
    else if (msg.type === 'hello' && MODE === 'main') send({ type: 'go', cur, frag });
  }
  if (bc) bc.onmessage = e => receive(e.data);
  addEventListener('message', e => { if (e.data && e.data.demDeck) receive(e.data.demDeck); });

  // ---------- presenter view ----------
  let pnext, pnotes, ptimer, pcount, t0 = Date.now();
  if (MODE === 'presenter') {
    const bar = document.body.appendChild(el('div', { id: 'pbar' }, '<span class="p-label">Presenter view</span><span class="count"></span><span class="timer" title="Click to reset">00:00</span><span class="flag">Audience screen is blacked out (B)</span>'));
    pcount = bar.querySelector('.count'); ptimer = bar.querySelector('.timer');
    ptimer.onclick = () => t0 = Date.now();
    const pv = document.body.appendChild(el('div', { id: 'pview' }));
    pv.appendChild(el('div', { className: 'p-label' }, 'Next'));
    pnext = pv.appendChild(el('iframe', { id: 'pnext', title: 'Next slide' }));
    pnotes = pv.appendChild(el('div', { id: 'pnotes' }));
    setInterval(() => { const s = Math.floor((Date.now() - t0) / 1000); ptimer.textContent = String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); }, 500);
  }
  function updatePresenter() {
    const base = location.pathname + '?embed';
    const total = steps(slides[cur]).length;
    const label = frag < total ? `Slide ${cur + 1} — next click: step ${frag + 1} of ${total}` : (cur + 1 < slides.length ? `Slide ${cur + 2}` : 'End of deck');
    pnext.previousSibling.textContent = 'Next · ' + label;
    const target = frag < total ? cur + 1 : cur + 2;
    const want = base + '#' + Math.min(target, slides.length);
    if (pnext.dataset.src !== want) { pnext.dataset.src = want; try { if (!pnext.src) throw 0; pnext.contentWindow.location.replace(want); } catch (e) { pnext.src = want; } }
    pcount.textContent = `${cur + 1} / ${slides.length}`;
    pnotes.textContent = slides[cur].dataset.notes || 'No notes for this slide.';
  }
  function openPresenter() {
    popup = window.open(location.pathname + '?presenter#' + (cur + 1), 'dem-presenter', 'width=1400,height=820');
  }

  // ---------- blackout + laser ----------
  function toggleBlack() {
    const on = MODE === 'presenter' ? !document.body.classList.contains('remote-black') : !document.body.classList.contains('blackout');
    if (MODE === 'presenter') document.body.classList.toggle('remote-black', on); else document.body.classList.toggle('blackout', on);
    send({ type: 'black', on });
  }
  function showLaser(pos) {
    if (!pos) { laser.style.display = 'none'; return; }
    laser.style.display = 'block'; laser.style.left = pos[0] + 'px'; laser.style.top = pos[1] + 'px';
  }
  stage.addEventListener('mousemove', e => {
    if (!document.body.classList.contains('laser')) return;
    const r = deck.getBoundingClientRect();
    const pos = [(e.clientX - r.left) / r.width * 1600, (e.clientY - r.top) / r.height * 900];
    showLaser(pos); send({ type: 'laser', pos });
  });
  function toggleLaser() {
    const on = document.body.classList.toggle('laser');
    if (!on) { showLaser(null); send({ type: 'laser', pos: null }); }
  }

  // ---------- overview ----------
  function toggleOverview() {
    document.body.classList.toggle('overview');
    if (document.body.classList.contains('overview')) slides[cur].scrollIntoView({ block: 'center' }); else fit();
  }

  // ---------- input ----------
  if (MODE !== 'embed') {
    addEventListener('keydown', e => {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      const k = e.key.length === 1 ? e.key.toLowerCase() : e.key;
      if (document.body.classList.contains('overview')) {
        if (k === 'o' || k === 'Escape' || k === 'Enter') toggleOverview();
        else if (k === 'ArrowRight') go(cur + 1, 'all'); else if (k === 'ArrowLeft') go(cur - 1, 'all');
        return;
      }
      if (['ArrowRight', 'ArrowDown', 'PageDown', ' ', 'Enter'].includes(k)) { e.preventDefault(); next(); }
      else if (['ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace'].includes(k)) { e.preventDefault(); prev(); }
      else if (k === 'Home') go(0, 0); else if (k === 'End') go(slides.length - 1, 'all');
      else if (k === 'o') toggleOverview();
      else if (k === 's') notes.classList.toggle('show');
      else if (k === 'p' && MODE === 'main') openPresenter();
      else if (k === 'b' || k === '.') toggleBlack();
      else if (k === 'l') toggleLaser();
      else if (k === 'f') { document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen(); }
    });
    deck.addEventListener('click', e => {
      if (document.body.classList.contains('overview') || document.body.classList.contains('laser')) return;
      (e.clientX < deck.getBoundingClientRect().left + deck.getBoundingClientRect().width / 3 ? prev : next)();
    });
    let tx = null;
    addEventListener('touchstart', e => tx = e.touches[0].clientX, { passive: true });
    addEventListener('touchend', e => { if (tx === null) return; const d = e.changedTouches[0].clientX - tx; if (Math.abs(d) > 50) (d < 0 ? next : prev)(); tx = null; });
  }
  addEventListener('hashchange', () => { const n = parseInt(location.hash.slice(1), 10); if (!isNaN(n) && n - 1 !== cur) go(n - 1, 'all', MODE === 'embed'); });
  addEventListener('resize', fit);

  fit();
  const start = parseInt(location.hash.slice(1), 10);
  go(isNaN(start) ? 0 : start - 1, MODE === 'embed' ? 'all' : 0, MODE === 'embed');
  if (MODE === 'presenter') send({ type: 'hello' });

  window.deck = { go, next, prev, get cur() { return cur; }, get frag() { return frag; }, slides };
})();
