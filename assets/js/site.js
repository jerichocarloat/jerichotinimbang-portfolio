/* Jericho Tinimbang — portfolio interactions. No dependencies.
   Motion model: nothing plays on load. Transforms are a linear function of scroll position,
   so the page is always in a correct state wherever you land on it. */
(() => {
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  /* scroll-driven CSS animations run off the main thread, in step with the scroll itself. Phones use them where they exist;
     script that follows the scroll runs a frame behind a finger, and at half the refresh rate on 120 Hz screens. */
  const sda = !reduce && !!(window.CSS && CSS.supports && CSS.supports('animation-timeline: scroll()') && CSS.supports('animation-range: entry 0% exit 100%'));
  if (sda) root.classList.add('sda');

  /* ---------- theme toggle (OS or viewer sets the default; a choice is remembered) ---------- */
  const store = { get(k) { try { return localStorage.getItem(k); } catch { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch {} } };
  const isDark = () => root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
  $$('.theme').forEach(b => b.addEventListener('click', () => {
    const next = isDark() ? 'light' : 'dark';
    root.dataset.theme = next; store.set('jt-theme', next);
  }));

  /* ---------- scroll engine ---------- */
  const fx = [];
  let vh = innerHeight, vw = root.clientWidth, ticking = false, last = performance.now();
  const loop = now => {
    ticking = false;
    const dt = Math.min(.05, (now - last) / 1000); last = now;
    const y = scrollY; let more = false;
    for (const f of fx) if (f.frame(y, dt)) more = true;
    if (more) request();
  };
  const request = () => { if (!ticking) { ticking = true; requestAnimationFrame(loop); } };
  const measure = () => {
    vh = innerHeight; vw = root.clientWidth;
    root.classList.add('measuring');
    for (const f of fx) f.measure && f.measure();
    root.classList.remove('measuring');
    for (const f of fx) f.dirty && f.dirty();
    last = performance.now(); request();
  };
  const top = el => el.getBoundingClientRect().top + scrollY;

  /* phones and tablets: copies of the grid's cards float around the headline and scatter upwards as the reader scrolls.
     The real cards stay in the grid below, so nothing ever flies across the photo and the name. */
  const narrow = matchMedia('(max-width: 900px)'), heroBox = $('.hero');
  const SPEC = [['.g-phone', 15, 14, -8, 'p'], ['.g-cerca', 50, 9, 8, 't'], ['.g-ww', 87, 9, 20, 't'], ['.g-li', 66, 25, 10, 'l'],
    ['.g-mh', 13, 77, -18, 't'], ['.g-tools', 79, 81, 8, 'w'], ['.g-ig', 44, 92, -9, 'l'], ['.g-amber', 8, 94, 16, 't']];
  let floats = null;
  const buildFloats = () => {
    if (floats || !heroBox || !narrow.matches || !$('.pgrid')) return;
    const layer = document.createElement('div'); layer.className = 'hero-float'; layer.setAttribute('aria-hidden', 'true'); layer.inert = true;
    floats = SPEC.map(([sel, x, y, r, kind], i) => {
      const src = $('.pgrid ' + sel); if (!src) return null;
      const el = src.cloneNode(true);
      for (const a of ['data-fly', 'data-fly-s', 'data-lb', 'data-cap', 'data-rel', 'href', 'aria-label', 'style']) el.removeAttribute(a);
      el.tabIndex = -1; el.classList.remove('rest', 'tip', 'in');
      $$('img', el).forEach(im => { im.loading = 'eager'; im.removeAttribute('fetchpriority'); im.alt = ''; });
      const low = y > 50, sp = .32 + (i * 7 % 5) * .15, side = x < 50 ? -1 : 1, spin = (i % 2 ? 1 : -1) * (12 + i * 3);
      const w = document.createElement('span'); w.className = 'hf hf-' + kind + (low ? ' hf-low' : '');
      w.style.cssText = `--x:${x}%;--y:${y}%;--r:${r}deg;--bi:${i};--side:${side};--sp:${sp.toFixed(2)};--spin:${(spin * (low ? 1.6 : 1)).toFixed(1)}deg`;
      w.append(el); layer.append(w);
      return { el: w, low, sp, side, spin };
    }).filter(Boolean);
    heroBox.prepend(layer);
    requestAnimationFrame(() => requestAnimationFrame(() => floats.forEach(f => f.el.classList.add('in'))));
  };
  buildFloats();
  if (narrow.addEventListener) narrow.addEventListener('change', buildFloats);
  /* the hero's endless animations (headline colours, drifting cards) stop while it is off screen */
  if (heroBox && 'IntersectionObserver' in window) new IntersectionObserver(es => root.classList.toggle('hero-out', !es[es.length - 1].isIntersecting)).observe(heroBox);

  if (sda && 'IntersectionObserver' in window) {
    const near = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('live', e.isIntersecting)), { rootMargin: '30% 0px 30% 0px' });
    $$('.rows, .bels').forEach(el => near.observe(el));
  }

  /* phones and tablets: things arrive once, on a timed transition, instead of following the scroll */
  const once = (els, cls) => {
    if (reduce || !els.length || !narrow.matches || !('IntersectionObserver' in window)) return;
    const ob = new IntersectionObserver(es => {
      let n = 0;
      for (const e of es) {
        if (!e.isIntersecting && e.boundingClientRect.top >= 0) continue;
        const el = e.target; ob.unobserve(el);
        el.style.transitionDelay = Math.min(n++, 4) * 70 + 'ms'; el.classList.add('in');
        setTimeout(() => { el.classList.remove(cls); el.style.transitionDelay = ''; }, 1500);
      }
    }, { rootMargin: '0px 0px -7% 0px' });
    els.forEach(el => { el.classList.add(cls); ob.observe(el); });
  };
  {
    const cells = $$('.pgrid .blk, .pnotes .blk'), w = root.clientWidth;
    cells.forEach((el, i) => {
      const b = el.getBoundingClientRect();
      el.style.setProperty('--tsx', b.width > w * .7 ? 0 : (b.left + b.width / 2 < w / 2 ? -1 : 1));
      el.style.setProperty('--trot', (((i * 37) % 9 - 4) * 1.3).toFixed(1) + 'deg');
    });
    once(cells, 'tip'); once($$('[data-rise]'), 'up1'); once($$('.pv'), 'grow1');
  }

  if (!reduce) {
    if (heroBox) fx.push({
      p: -1,
      measure() { this.on = narrow.matches && !!floats && !sda; this.h = heroBox.offsetHeight; if (!this.on && floats) for (const f of floats) { f.el.style.transform = ''; f.el.style.opacity = ''; } },
      dirty() { this.p = -1; },
      frame(y) {
        if (!this.on) return false;
        const p = clamp(y / (this.h * .92)); if (p === this.p) return false; this.p = p;
        for (const f of floats) {
          /* cards above the headline fly up and out; cards below it slide off to the sides, so none of them crosses the text */
          const tx = f.low ? f.side * p * vw * (.5 + f.sp * .5) : f.side * p * 64 * (1 + f.sp), ty = f.low ? p * 24 : -p * this.h * f.sp;
          f.el.style.transform = p < .001 ? '' : `translate3d(${tx.toFixed(1)}px,${ty.toFixed(1)}px,0) rotate(${(p * f.spin * (f.low ? 1.6 : 1)).toFixed(2)}deg) scale(${(1 - p * .14).toFixed(3)})`;
          const a = f.low ? .12 : .45;
          f.el.style.opacity = p < a ? '' : (1 - clamp((p - a) / .5)).toFixed(3);
        }
        return false;
      },
    });

    /* hero → grid: the cards floating around the headline are the grid's own blocks.
       They travel linearly from a tilted hero position to their place in the grid. */
    const hero = $('.hero'), grid = $('.pgrid');
    if (hero && grid) {
      const blocks = $$('.blk[data-fly], .blk[data-rel]', grid.parentElement).map(el => ({ el }));
      const small = matchMedia('(max-width: 560px)');
      /* the cards only travel where the profile sits beside the grid; on narrower screens they would fly over the photo and name */
      const wide = matchMedia('(min-width: 901px)');
      const fly = {
        p: -1, E: 1, on: false,
        measure() {
          this.on = wide.matches;
          root.classList.toggle('fly-on', this.on);
          if (!this.on) { for (const b of blocks) { b.el.style.transform = ''; b.el.style.opacity = ''; b.el.classList.add('rest'); b.rest = true; } return; }
          const h = hero.getBoundingClientRect(), hy = h.top + scrollY;
          const bw = Math.min(h.width, 1440), bx = h.left + (h.width - bw) / 2;
          this.E = Math.max(240, top(grid) - vh * .1);
          for (const b of blocks) {
            const d = b.el.dataset;
            if (d.rel) { const [dx, dy, r = 0, s = 1, o] = d.rel.split(',').map(Number); Object.assign(b, { dx, dy, r, s, o: Number.isFinite(o) ? o : null, rel: true }); continue; }
            let [hx, hyp, r = 0] = ((small.matches && d.flyS) || d.fly).split(',').map(Number);
            /* between phone and desktop the cards are large relative to the hero, so push them outwards */
            if (!small.matches && bw < 1100) { const k = 1 + (1100 - bw) / 760; hx = 50 + (hx - 50) * k; hyp = 50 + (hyp - 50) * (1 + (k - 1) * .6); }
            const rc = b.el.getBoundingClientRect();
            b.dx = bx + bw * hx / 100 - (rc.left + rc.width / 2);
            b.dy = hy + h.height * hyp / 100 - (rc.top + scrollY + rc.height / 2);
            b.r = r; b.s = 1; b.o = null;
          }
          blocks.forEach((b, i) => { b.t = parseFloat(b.el.dataset.tilt || '0'); b.d = .5 + (i * 7 % 5) * .3; });
        },
        dirty() { this.p = -1; },
        mx: 0, my: 0, tx: 0, ty: 0,
        frame(y) {
          if (!this.on) return false;
          const p = clamp(y / this.E);
          /* the cards also lean a little towards the pointer while they are up in the hero */
          this.mx += (this.tx - this.mx) * .08; this.my += (this.ty - this.my) * .08;
          const moving = Math.abs(this.tx - this.mx) > .002 || Math.abs(this.ty - this.my) > .002;
          if (p === this.p && !moving) return false;
          this.p = p; const q = 1 - p;
          for (const b of blocks) {
            const rest = q < .0005;
            if (rest !== b.rest) { b.rest = rest; b.el.classList.toggle('rest', rest); }
            const ox = b.rel ? 0 : this.mx * 34 * b.d * q, oy = b.rel ? 0 : this.my * 26 * b.d * q;
            b.el.style.transform = rest ? '' : `translate3d(${(b.dx * q + ox).toFixed(1)}px,${(b.dy * q + oy).toFixed(1)}px,0) rotate(${(b.t + (b.r - b.t) * q + this.mx * 2 * b.d * q).toFixed(2)}deg) scale(${(1 + (b.s - 1) * q).toFixed(3)})`;
            if (b.o != null) b.el.style.opacity = (b.o + (1 - b.o) * p).toFixed(3);
          }
          return moving && p < 1;
        },
      };
      fx.push(fly);
      addEventListener('pointermove', e => {
        if (e.pointerType !== 'mouse' || !fly.on || fly.p >= 1) return;
        fly.tx = e.clientX / innerWidth - .5; fly.ty = e.clientY / innerHeight - .5; request();
      }, { passive: true });
    }

    /* rise: an element travels up by N px while it scrolls into view (optionally spring-smoothed) */
    const rises = $$('[data-rise]').map(el => ({ el, amt: +el.dataset.rise, spring: el.hasAttribute('data-spring'), cur: null }));
    if (rises.length) fx.push({
      measure() { this.on = vw > 900; for (const r of rises) { const b = r.el.getBoundingClientRect(); r.top = b.top + scrollY; r.h = Math.max(1, b.height); r.a = Math.min(r.amt, vh * .45); if (!this.on) r.el.style.transform = ''; } },
      dirty() { for (const r of rises) r.cur = null; },
      frame(y, dt) {
        if (!this.on) return false;
        let more = false;
        for (const r of rises) {
          const target = (1 - clamp((y + vh - r.top) / r.h)) * r.a;
          if (r.cur == null || !r.spring) r.cur = target;
          else { r.cur += (target - r.cur) * (1 - Math.exp(-dt * 16)); if (Math.abs(target - r.cur) > .3) more = true; else r.cur = target; }
          r.el.style.transform = r.cur < .05 ? '' : `translate3d(0,${r.cur.toFixed(1)}px,0)`;
        }
        return more;
      },
    });

    /* previews: each card shrinks to 88% while it scrolls in, pins, and is covered by the next */
    const pvs = $$('.pv').map(el => ({ el, mark: el.previousElementSibling }));
    if (pvs.length > 1) fx.push({
      measure() { for (const p of pvs) { p.top = top(p.mark && p.mark.classList.contains('pv-mark') ? p.mark : p.el); p.h = Math.max(1, p.el.offsetHeight); } this.on = vw > 760; if (!this.on) for (const p of pvs) p.el.style.transform = ''; },
      frame(y) {
        if (!this.on) return false;
        pvs.forEach((p, i) => {
          const s = 1 - .05 * clamp((y + vh - p.top) / p.h);
          p.el.style.transform = `scale(${s.toFixed(4)})`;
        });
      },
    });

    /* rows: odd rows slide left, even rows slide right, across the time the block is in view */
    $$('.rows').forEach(box => {
      const rows = $$('.srow', box);
      fx.push({
        measure() { const b = box.getBoundingClientRect(); this.top = b.top + scrollY; this.h = Math.max(1, b.height); this.k = clamp(vw / 1440, .6, 1.4); this.on = !(sda && narrow.matches); if (!this.on) rows.forEach(r => { r.style.transform = ''; }); },
        frame(y) {
          if (!this.on) return false;
          const p = clamp((y + vh - this.top) / (this.h + vh));
          rows.forEach(r => { const x = r.classList.contains('r') ? 900 * p * this.k : -700 * p * this.k; r.style.transform = `translate3d(${x.toFixed(1)}px,0,0)`; });
        },
      });
    });

    /* brand elements: each one travels and turns a little as its section crosses the screen.
       On wide screens they move up and down; on phones they sit in a row and slide apart sideways, so they never reach the text. */
    const drifts = $$('.bel').map((el, i) => ({ el, k: +el.dataset.drift || .2, spin: +el.dataset.spin || 0, r: +el.dataset.r || 0, side: i % 2 ? 1 : -1 }));
    if (drifts.length) {
      const phone = matchMedia('(max-width: 760px)');
      for (const d of drifts) { d.el.style.setProperty('--side', d.side); d.el.style.setProperty('--k', d.k); d.el.style.setProperty('--spin', d.spin + 'deg'); }
      fx.push({
        measure() {
          this.small = phone.matches; this.amp = clamp(vw / 1200, .6, 1) * 420; this.css = sda && this.small;
          for (const d of drifts) { d.el.style.translate = ''; if (this.css) d.el.style.rotate = ''; const b = d.el.getBoundingClientRect(); d.c = b.top + scrollY + b.height / 2; d.on = b.width > 0; d.flow = d.el.parentElement.classList.contains('flow'); }
        },
        frame(y) {
          if (this.css) return false;
          for (const d of drifts) {
            if (!d.on) continue;
            const t = (y + vh / 2 - d.c) / vh;
            if (t < -1.1 || t > 1.1) continue;
            d.el.style.translate = this.small ? `${(t * d.side * (26 + d.k * 80)).toFixed(1)}px ${(t > 0 ? -t * (30 + d.k * 90) : -t * 12).toFixed(1)}px` : `0 ${(-t * d.k * this.amp * (d.flow ? .5 : 1)).toFixed(1)}px`;
            d.el.style.rotate = `${(d.r + t * d.spin).toFixed(2)}deg`;
          }
        },
      });
    }

    addEventListener('scroll', request, { passive: true });
    const touch = matchMedia('(pointer: coarse)');
    let rw, lastW = root.clientWidth;
    addEventListener('resize', () => {
      if (touch.matches && root.clientWidth === lastW) return;
      lastW = root.clientWidth; clearTimeout(rw); rw = setTimeout(measure, 150);
    });
    addEventListener('orientationchange', () => setTimeout(measure, 300));
    addEventListener('load', measure);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);
    measure();
  }

  /* ---------- nav: stays out of the way over the home hero ---------- */
  const nav = $('.nav'), heroEl = $('.hero');
  if (nav && heroEl) {
    let edge = heroEl.offsetHeight * .6, off = null;
    const upd = () => { const v = scrollY < edge; if (v !== off) nav.classList.toggle('is-off', off = v); };
    upd(); addEventListener('scroll', upd, { passive: true });
    addEventListener('resize', () => { edge = heroEl.offsetHeight * .6; upd(); });
  }

  /* ---------- appear on scroll (0.6s, 24px, staggered 0.1s) and page-load mount ---------- */
  $$('[data-stagger]').forEach(g => [...g.children].forEach((c, i) => c.style.setProperty('--i', i % 4)));
  const io = 'IntersectionObserver' in window && !reduce
    ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: 0 })
    : null;
  $$('.rv, .bel').forEach(el => io ? io.observe(el) : el.classList.add('in'));
  requestAnimationFrame(() => requestAnimationFrame(() => $$('.mount').forEach(el => el.classList.add('in'))));

  /* ---------- intro (home page, opened at the top): the four shapes gather, then fly to the signature above the headline ---------- */
  const intro = $('.intro');
  if (intro && root.classList.contains('intro-on')) {
    const hold = e => e.preventDefault(), evs = ['wheel', 'touchmove'];
    evs.forEach(t => addEventListener(t, hold, { passive: false }));
    const clear = () => root.classList.remove('intro-on', 'intro-go', 'intro-land');
    const land = () => { evs.forEach(t => removeEventListener(t, hold)); root.classList.add('intro-land'); intro.remove(); setTimeout(clear, 1700); };
    const go = () => {
      if (!root.classList.contains('intro-on')) return intro.remove();
      const from = $$('.sg', intro), to = $$('.wordmark .sg'), nf = $('.intro-name', intro), nt = $('.wordmark-t');
      $$('.blk[data-fly]').forEach((b, i) => b.style.setProperty('--bi', i));
      root.classList.add('intro-go');
      if (scrollY > 4 || from.length !== 4 || to.length !== 4 || !nf || !nt || !nf.animate) { intro.style.transition = 'opacity .5s'; intro.style.opacity = 0; return setTimeout(land, 520); }
      const A = from.map(el => el.getBoundingClientRect()), B = to.map(el => el.getBoundingClientRect());
      const na = nf.getBoundingClientRect(), nb = nt.getBoundingClientRect(), nw = nf.offsetWidth, ink = getComputedStyle(nt).color, ink0 = getComputedStyle(nf).color;
      const E = 'cubic-bezier(.76, 0, .24, 1)', D = 950, jobs = [];
      const lift = (el, r, extra) => { Object.assign(el.style, { position: 'fixed', left: r.left + 'px', top: r.top + 'px', margin: 0, animation: 'none', transformOrigin: '0 0', zIndex: 2 }, extra); intro.append(el); };
      from.forEach((el, i) => {
        lift(el, A[i], { width: A[i].width + 'px', height: A[i].height + 'px' });
        jobs.push(el.animate([{ transform: 'none' }, { transform: `translate(${B[i].left - A[i].left}px, ${B[i].top - A[i].top}px) scale(${B[i].width / A[i].width})` }], { duration: D, delay: i * 45, easing: E, fill: 'forwards' }).finished);
      });
      lift(nf, na, {});
      jobs.push(nf.animate([{ transform: `scale(${na.width / nw})`, color: ink0 }, { transform: `translate(${nb.left - na.left}px, ${nb.top - na.top}px) scale(${nb.width / nw})`, color: ink }], { duration: D, delay: 60, easing: E, fill: 'forwards' }).finished);
      Promise.all(jobs).then(() => setTimeout(land, 40), land);
    };
    const wait = Math.max(0, 2750 - (performance.now() - (window.__intro || performance.now())));
    Promise.all([document.fonts && document.fonts.ready, new Promise(r => setTimeout(r, wait))]).then(go, go);
  }

  /* ---------- image deck: click sends the top card to the back ---------- */
  $$('.deck').forEach(deck => {
    const order = $$('.deck-card', deck), cap = $('.deck-cap', deck);
    const apply = () => { order.forEach((c, i) => { c.style.setProperty('--k', i); c.dataset.k = i; }); if (cap) cap.textContent = order[0].dataset.cap || ''; };
    apply();
    let busy = false;
    const next = () => {
      if (busy) return; busy = true;
      const t = order[0]; t.classList.add('out');
      setTimeout(() => { order.push(order.shift()); apply(); t.classList.remove('out'); busy = false; }, reduce ? 0 : 260);
    };
    deck.addEventListener('click', next);
  });

  /* ---------- draggable number cards (desktop pointers only) ---------- */
  const fine = matchMedia('(min-width: 901px) and (pointer: fine)');
  $$('.drag-area').forEach(area => {
    $$('.dcard-in', area).forEach(el => {
      let ox = 0, oy = 0, sx = 0, sy = 0, on = false, b = null;
      const bounds = () => {
        const a = area.getBoundingClientRect(), r = el.getBoundingClientRect(), m = 10;
        return { minX: a.left + m - (r.left - ox), maxX: a.right - m - (r.right - ox), minY: a.top + m - (r.top - oy), maxY: a.bottom - m - (r.bottom - oy) };
      };
      const soft = (v, lo, hi) => v < lo ? lo + (v - lo) * .35 : v > hi ? hi + (v - hi) * .35 : v;
      el.addEventListener('pointerdown', e => {
        if (!fine.matches) return;
        on = true; b = bounds(); sx = e.clientX - ox; sy = e.clientY - oy;
        el.classList.remove('settle'); el.setPointerCapture(e.pointerId); el.style.zIndex = 5;
      });
      el.addEventListener('pointermove', e => {
        if (!on) return;
        ox = soft(e.clientX - sx, b.minX, b.maxX); oy = soft(e.clientY - sy, b.minY, b.maxY);
        el.style.translate = `${ox.toFixed(1)}px ${oy.toFixed(1)}px`;
      });
      const end = () => {
        if (!on) return; on = false;
        ox = clamp(ox, b.minX, b.maxX); oy = clamp(oy, b.minY, b.maxY);
        el.classList.add('settle'); el.style.translate = `${ox.toFixed(1)}px ${oy.toFixed(1)}px`; el.style.zIndex = '';
      };
      el.addEventListener('pointerup', end); el.addEventListener('pointercancel', end);
    });
  });

  /* ---------- résumé: bring the card behind to the front ---------- */
  $$('.cards2').forEach(box => {
    const btn = $('[data-swap]', box.parentElement);
    const set = v => { box.classList.toggle('swap', v); if (btn) { btn.textContent = v ? btn.dataset.b : btn.dataset.a; btn.setAttribute('aria-pressed', String(v)); } };
    box.addEventListener('click', e => {
      if (matchMedia('(max-width: 900px)').matches || e.target.closest('a')) return;
      const card = e.target.closest('.rcard'); if (!card) return;
      const swapped = box.classList.contains('swap');
      if (card.classList.contains('is-back') && !swapped) set(true);
      else if (card.classList.contains('is-front') && swapped) set(false);
    });
    if (btn) btn.addEventListener('click', () => set(!box.classList.contains('swap')));
  });

  /* ---------- copy buttons ---------- */
  $$('[data-copy]').forEach(b => b.addEventListener('click', async () => {
    const label = b.textContent;
    try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = 'Copied'; }
    catch { const t = $(b.dataset.target || 'x-none'); if (t) { const r = document.createRange(); r.selectNodeContents(t); const s = getSelection(); s.removeAllRanges(); s.addRange(r); } b.textContent = 'Selected, now copy'; }
    setTimeout(() => (b.textContent = label), 1800);
  }));

  /* ---------- lightbox for images and video ---------- */
  const items = $$('[data-lb]');
  if (items.length) {
    let idx = 0, box = null, lastFocus = null;
    const icon = d => `<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${d}"/></svg>`;
    const show = i => {
      idx = (i + items.length) % items.length;
      const el = items[idx], src = el.dataset.lb, stage = $('.lb-stage', box), cap = el.dataset.cap || ($('img', el) || {}).alt || '';
      stage.innerHTML = '';
      if (/\.(mp4|webm|mov)$/i.test(src)) { const v = document.createElement('video'); v.src = src; v.controls = true; v.autoplay = true; v.playsInline = true; stage.append(v); }
      else { const im = new Image(); im.src = src; im.alt = cap; stage.append(im); }
      $('.lb-cap', box).textContent = cap;
      $('.lb-count', box).textContent = `${idx + 1} / ${items.length}`;
    };
    const close = () => { if (!box) return; box.classList.remove('on'); const b = box; box = null; setTimeout(() => b.remove(), 300); document.body.style.overflow = ''; lastFocus && lastFocus.focus(); };
    const open = i => {
      lastFocus = document.activeElement;
      box = document.createElement('div'); box.className = 'lb'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', 'Viewer');
      box.innerHTML = `<div class="lb-top"><span class="lb-cap"></span><span class="row" style="--s:10px"><span class="lb-count num"></span><button class="lb-btn" data-x aria-label="Close">${icon('M3 3l10 10M13 3L3 13')}</button></span></div><div class="lb-stage"></div><div class="lb-nav"><button class="lb-btn" data-p aria-label="Previous">${icon('M10 3L5 8l5 5')}</button><button class="lb-btn" data-n aria-label="Next">${icon('M6 3l5 5-5 5')}</button></div>`;
      document.body.append(box); document.body.style.overflow = 'hidden';
      box.addEventListener('click', e => { if (e.target.closest('[data-x]') || e.target === box || e.target.classList.contains('lb-stage')) close(); else if (e.target.closest('[data-p]')) show(idx - 1); else if (e.target.closest('[data-n]')) show(idx + 1); });
      show(i); requestAnimationFrame(() => box && box.classList.add('on')); $('[data-x]', box).focus();
    };
    items.forEach((el, i) => el.addEventListener('click', e => { e.preventDefault(); open(i); }));
    addEventListener('keydown', e => { if (!box) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(idx - 1); if (e.key === 'ArrowRight') show(idx + 1); });
  }
})();
