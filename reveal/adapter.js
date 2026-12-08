/* =========================================================
   reveal.js adapter for the DEM decks.
   The slides are the same HTML as the plain deck (deck/build.py). This script
   turns their conventions into reveal.js ones before reveal starts:
     .frag + data-f   -> .fragment + data-fragment-index (same click order)
     data-hl          -> adds .lit to targets while that step is the latest
     data-seq         -> task-state animation on dag-run slides
     data-section     -> agenda bar + page number in the footer
     data-notes       -> speaker notes (reveal reads this attribute itself)
   ========================================================= */
(() => {
  const AGENDA = window.DECK_AGENDA || [];
  const slides = [...document.querySelectorAll('.reveal .slides > section')];
  const el = (tag, cls, html = '') => { const e = document.createElement(tag); e.className = cls; e.innerHTML = html; return e; };

  // ---------- footer: agenda bar + page number ----------
  slides.forEach((s, n) => {
    if (n > 0) s.appendChild(el('div', 'pg', String(n + 1).padStart(2, '0') + ' / ' + slides.length));
    if (s.dataset.section && AGENDA.length) {
      const bar = el('div', 'agenda');
      AGENDA.forEach(a => bar.appendChild(el('span', a.id === s.dataset.section ? 'on' : '', a.label)));
      s.appendChild(bar);
    }
  });

  // ---------- fragments: same grouping as deck.js ----------
  // data-f="n" groups fragments into click n; without it, each fragment is its own click in page order
  slides.forEach(s => {
    const fs = [...s.querySelectorAll('.frag')];
    const keys = fs.map((f, i) => f.dataset.f !== undefined ? Number(f.dataset.f) : i);
    const order = [...new Set(keys)].sort((a, b) => a - b);
    fs.forEach((f, i) => { f.classList.add('fragment'); f.dataset.fragmentIndex = order.indexOf(keys[i]); });
  });

  // ---------- Saxion logo slots ----------
  document.querySelectorAll('[data-brand-logo]').forEach(slot => {
    const tries = ['assets/saxion-logo.svg', 'assets/saxion-logo.png'];
    const img = new Image(); img.className = 'brand-logo'; img.alt = 'Saxion';
    let i = 0;
    img.onerror = () => { i++; if (i < tries.length) img.src = tries[i]; else slot.innerHTML = '<span class="brand-ph">Saxion logo → assets/saxion-logo.svg</span>'; };
    img.onload = () => slot.classList.add('has-logo');
    img.src = tries[0]; slot.appendChild(img);
  });

  // ---------- highlights: data-hl on the latest shown fragment ----------
  function paintLit(s) {
    if (!s) return;
    s.querySelectorAll('.lit').forEach(e => e.classList.remove('lit'));
    const shown = [...s.querySelectorAll('.fragment.visible')];
    if (!shown.length) return;
    const last = Math.max(...shown.map(f => Number(f.dataset.fragmentIndex)));
    shown.filter(f => Number(f.dataset.fragmentIndex) === last && f.dataset.hl)
      .forEach(f => s.querySelectorAll(f.dataset.hl).forEach(t => t.classList.add('lit')));
  }

  // ---------- task-state animation (dag-run) ----------
  const STATES = { q: 'queued', r: 'running', s: 'success', f: 'failed', u: 'upstream_failed', t: 'up_for_retry' };
  let timer = null;
  function runAnim(s) {
    clearInterval(timer);
    const dag = s && s.querySelector('[data-seq]');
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
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) timer = setInterval(step, +(dag.dataset.ms || 1100));
  }

  // ---------- current slide: .active starts the entrance animations ----------
  function enter(cur, prev) {
    if (prev) prev.classList.remove('active');
    if (cur) cur.classList.add('active');
    runAnim(cur);
    paintLit(cur);
  }

  Reveal.on('ready', e => enter(e.currentSlide));
  Reveal.on('slidechanged', e => enter(e.currentSlide, e.previousSlide));
  Reveal.on('fragmentshown', () => paintLit(Reveal.getCurrentSlide()));
  Reveal.on('fragmenthidden', () => paintLit(Reveal.getCurrentSlide()));
})();
