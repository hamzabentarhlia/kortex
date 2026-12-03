const root = document.documentElement;
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function store(key, value) {
  try {
    if (value === undefined) return localStorage.getItem(key);
    localStorage.setItem(key, value);
  } catch (e) {
    return null;
  }
  return value;
}

function track(name, props) {
  if (window.kxGA && typeof window.gtag === 'function') window.gtag('event', name, props || {});
}

const LEGACY_PAGES = { '/blog.html': '/fr/blog/', '/contact.html': '/fr/contact/', '/login.html': '/fr/login/', '/solutions.html': '/fr/how-it-works/', '/pricing.html': '/pricing/' };

function redirectLegacyPage() {
  const target = LEGACY_PAGES[location.pathname];
  if (target) location.replace(target + location.search);
}

window.kxTrack = (name, props) => track(name, props);

function initModules() {
  const els = [...document.querySelectorAll('[data-module]')];
  if (!els.length) return;
  const v = new URL(import.meta.url).search;
  const load = (el) => import('/assets/js/' + el.dataset.module + '.js' + v).then((m) => m.init(el)).catch(() => { });
  if (!('IntersectionObserver' in window)) { els.forEach(load); return; }
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => { if (en.isIntersecting) { io.unobserve(en.target); load(en.target); } });
  }, { rootMargin: '300px' });
  els.forEach((el) => io.observe(el));
}

function currentTheme() {
  const set = root.dataset.theme;
  if (set) return set;
  return window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
}

const THEME_COLORS = { light: '#F3EEE3', dark: '#0D2621' };

function syncThemeColor(theme) {
  document.querySelectorAll('meta[name="theme-color"]').forEach((meta) => { meta.setAttribute('content', THEME_COLORS[theme]); });
}

function initTheme() {
  if (!root.dataset.theme) {
    window.matchMedia('(prefers-color-scheme: light)').addEventListener('change', () => {
      if (root.dataset.theme) return;
      document.querySelectorAll('[data-theme-toggle]').forEach((b) => b.setAttribute('aria-pressed', String(currentTheme() === 'light')));
      syncThemeColor(currentTheme());
    });
  }
  syncThemeColor(currentTheme());
  document.querySelectorAll('[data-theme-toggle]').forEach((btn) => {
    const sync = () => btn.setAttribute('aria-pressed', String(currentTheme() === 'light'));
    sync();
    btn.addEventListener('click', () => {
      const next = currentTheme() === 'light' ? 'dark' : 'light';
      const apply = () => { root.dataset.theme = next; store('kx-theme', next); syncThemeColor(next); };
      if (document.startViewTransition && !reduceMotion) document.startViewTransition(apply); else apply();
      track('theme_toggle', { theme: next });
      document.querySelectorAll('[data-theme-toggle]').forEach((b) => b.setAttribute('aria-pressed', String(next === 'light')));
      if (window.Cal && window.Cal.ns && window.Cal.ns.kx) window.Cal.ns.kx('ui', { theme: next });
    });
  });
}

function initHeader() {
  const header = document.querySelector('[data-header]');
  if (!header) return;
  const onScroll = () => header.classList.toggle('is-scrolled', window.scrollY > 24);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });
}

function initMenus() {
  const toggles = [...document.querySelectorAll('[data-menu-toggle]')];
  const closeAll = (except) => {
    toggles.forEach((t) => {
      if (t === except) return;
      t.setAttribute('aria-expanded', 'false');
      document.getElementById(t.getAttribute('aria-controls')).hidden = true;
    });
  };
  toggles.forEach((toggle) => {
    const menu = document.getElementById(toggle.getAttribute('aria-controls'));
    toggle.addEventListener('click', (e) => {
      e.stopPropagation();
      const open = toggle.getAttribute('aria-expanded') !== 'true';
      closeAll(toggle);
      toggle.setAttribute('aria-expanded', String(open));
      menu.hidden = !open;
    });
    menu.addEventListener('keydown', (e) => {
      const items = [...menu.querySelectorAll('a')];
      const i = items.indexOf(document.activeElement);
      if (e.key === 'ArrowDown') { e.preventDefault(); items[(i + 1) % items.length].focus(); }
      if (e.key === 'ArrowUp') { e.preventDefault(); items[(i - 1 + items.length) % items.length].focus(); }
    });
    toggle.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        closeAll(toggle);
        toggle.setAttribute('aria-expanded', 'true');
        menu.hidden = false;
        const first = menu.querySelector('a');
        if (first) first.focus();
      }
    });
  });
  document.addEventListener('click', (e) => {
    if (!e.target.closest('.nav-menu')) closeAll();
  });
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    const open = toggles.find((t) => t.getAttribute('aria-expanded') === 'true');
    if (open) { closeAll(); open.focus(); }
  });
  document.addEventListener('focusin', (e) => {
    toggles.forEach((t) => {
      const li = t.parentElement;
      if (t.getAttribute('aria-expanded') === 'true' && !li.contains(e.target)) {
        t.setAttribute('aria-expanded', 'false');
        document.getElementById(t.getAttribute('aria-controls')).hidden = true;
      }
    });
  });
}

function initMobileMenu() {
  const openBtn = document.querySelector('[data-mobile-open]');
  const panel = document.getElementById('mobile-menu');
  if (!openBtn || !panel) return;
  const closeBtn = panel.querySelector('[data-mobile-close]');
  const focusables = () => [...panel.querySelectorAll('a,button')];
  const close = () => {
    panel.hidden = true;
    openBtn.setAttribute('aria-expanded', 'false');
    root.classList.remove('menu-open');
    openBtn.focus();
  };
  openBtn.addEventListener('click', () => {
    panel.hidden = false;
    openBtn.setAttribute('aria-expanded', 'true');
    root.classList.add('menu-open');
    closeBtn.focus();
  });
  closeBtn.addEventListener('click', close);
  panel.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') close();
    if (e.key !== 'Tab') return;
    const f = focusables();
    if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
    else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
  });
}

function animateCount(el) {
  if (reduceMotion) return;
  el.classList.add('is-counted');
  const text = el.dataset.count;
  if (!/^\d+$/.test(text)) return;
  const odo = document.createElement('span');
  odo.className = 'odo';
  odo.setAttribute('aria-hidden', 'true');
  [...text].forEach((ch, k) => {
    const col = document.createElement('span');
    col.className = 'odo-d';
    col.style.setProperty('--n', ch);
    col.style.setProperty('--k', String(k));
    for (let d = 0; d <= 9; d++) { const cell = document.createElement('span'); cell.textContent = String(d); col.append(cell); }
    odo.append(col);
  });
  const sr = document.createElement('span');
  sr.className = 'odo-sr';
  sr.textContent = text;
  el.textContent = '';
  el.append(sr, odo);
  requestAnimationFrame(() => requestAnimationFrame(() => odo.classList.add('is-rolling')));
  const fact = el.closest('.fact');
  setTimeout(() => { if (fact) fact.classList.add('is-landed'); }, 900 + text.length * 90);
}

function initReveal() {
  if (!reduceMotion) {
    const vh = innerHeight;
    const late = [...document.querySelectorAll('main .section-head, main .vx, main .faq, main .compare, main .tbl-wrap, main .answer-block, main .prose > h2, main .vs, main .split > .glass')]
      .filter((el) => !el.closest('.reveal,.reveal-group') && el.getBoundingClientRect().top > vh);
    late.forEach((el) => el.classList.add('reveal'));
  }
  document.querySelectorAll('.draw svg').forEach((svg) => {
    svg.querySelectorAll('rect,text').forEach((el, i) => el.style.setProperty('--i', Math.min(i, 30)));
  });
  document.querySelectorAll('.reveal-group').forEach((g) => {
    [...g.children].forEach((el, i) => el.style.setProperty('--i', Math.min(i, 8)));
  });
  const items = document.querySelectorAll('.reveal,.reveal-group,.draw,.divider,.path-wrap,[data-count],[data-fill]');
  if (!('IntersectionObserver' in window) || reduceMotion) {
    items.forEach((el) => {
      el.classList.add('is-in');
      if (el.dataset.count) el.textContent = el.dataset.count;
    });
    return;
  }
  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      const el = entry.target;
      el.classList.add('is-in');
      if (el.dataset.count) animateCount(el);
      io.unobserve(el);
    });
  }, { rootMargin: '0px 0px 15% 0px', threshold: 0 });
  items.forEach((el) => io.observe(el));
}

function initTicks() {
  if (reduceMotion || !('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (!en.isIntersecting) return;
      io.unobserve(en.target);
      const el = en.target;
      const end = Number(el.textContent);
      let n = 0;
      const step = () => {
        n += Math.max(1, Math.ceil(end / 8));
        if (n >= end) { el.textContent = String(end).padStart(2, '0'); return; }
        el.textContent = String(n).padStart(2, '0');
        setTimeout(step, 45);
      };
      el.textContent = '00';
      setTimeout(step, 60);
    });
  }, { threshold: 0.6 });
  document.querySelectorAll('.sx-n').forEach((el) => { if (el.getBoundingClientRect().top > innerHeight * 0.9) io.observe(el); });
}

function initTyping() {
  if (reduceMotion || !('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (!en.isIntersecting) return;
      io.unobserve(en.target);
      const el = en.target;
      const full = el.textContent;
      el.style.minHeight = el.offsetHeight + 'px';
      el.textContent = '';
      let i = 0;
      const tick = () => {
        i += 2;
        el.textContent = full.slice(0, i);
        if (i < full.length) setTimeout(tick, 18); else el.textContent = full;
      };
      setTimeout(tick, 120);
    });
  }, { threshold: 0.8 });
  document.querySelectorAll('[data-type]').forEach((el) => io.observe(el));
}

function initHeroDepth() {
  if (reduceMotion || !window.matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  const hero = document.querySelector('.hero-visual');
  if (!hero || !hero.querySelector('.hp-col-a')) return;
  window.addEventListener('pointermove', (e) => {
    const r = hero.getBoundingClientRect();
    if (r.bottom < 0 || r.top > innerHeight) return;
    const x = Math.max(-1, Math.min(1, ((e.clientX - r.left) / r.width - 0.5) * 2));
    const y = Math.max(-1, Math.min(1, ((e.clientY - r.top) / r.height - 0.5) * 2));
    hero.style.setProperty('--hx', x.toFixed(3));
    hero.style.setProperty('--hy', y.toFixed(3));
  }, { passive: true });
}

function initCursor() {
  if (reduceMotion || !window.matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  const v = new URL(import.meta.url).search;
  import('/assets/js/cursor.js' + v).then((m) => m.init()).catch(() => { });
}

function initPrefill() {
  const nf = document.querySelector('[data-nf-path]');
  if (nf) nf.textContent = 'echolith.studio' + location.pathname;
  const params = new URLSearchParams(location.search);
  const source = params.get('source');
  const field = document.querySelector('[data-prefill=source]');
  if (source && field) field.value = source.slice(0, 500);
  const plan = params.get('plan');
  const planField = document.querySelector('[data-prefill=plan]');
  if (plan && planField) planField.value = plan.slice(0, 40);
}

const LEAD_EVENTS = { newsletter: 'newsletter_signup', checklist: 'checklist_download' };

function initForms() {
  document.querySelectorAll('form[data-lead-form]').forEach((form) => {
    const name = form.dataset.formName || form.dataset.trackForm || 'form';
    const ok = form.querySelector('[data-form-ok]') || form.parentElement.querySelector('[data-form-status]');
    const fail = form.querySelector('[data-form-error]') || form.parentElement.querySelector('[data-form-error]');
    const button = form.querySelector('[type=submit]');
    form.addEventListener('submit', async (event) => {
      if (!window.fetch) return;
      event.preventDefault();
      if (ok) ok.hidden = true;
      if (fail) fail.hidden = true;
      const trap = form.querySelector('.hp');
      if (trap && trap.checked) { form.reset(); return; }
      if (button) button.disabled = true;
      try {
        const response = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
        if (!response.ok) throw new Error('rejected');
        track('generate_lead', { form_name: name, page: location.pathname });
        if (LEAD_EVENTS[name]) track(LEAD_EVENTS[name], { form_name: name, page: location.pathname });
        form.reset();
        if (form.dataset.thanks) { setTimeout(() => { location.href = form.dataset.thanks; }, 250); return; }
        [...form.children].forEach((c) => { if (c !== ok) c.hidden = true; });
        if (form.parentElement.contains(ok) && ok.hasAttribute('data-form-status')) form.hidden = true;
        if (ok) { ok.hidden = false; if (ok.hasAttribute('tabindex')) ok.focus(); }
      } catch (error) {
        if (fail) { fail.hidden = false; if (fail.hasAttribute('tabindex')) fail.focus(); }
      } finally {
        if (button) button.disabled = false;
      }
    });
  });
}

function initTracking() {
  document.addEventListener('click', (e) => {
    const el = e.target.closest('[data-cta],[data-track],a');
    if (!el) return;
    const cta = el.dataset.cta || el.dataset.track || '';
    const page = location.pathname;
    const a = el.closest('a');
    if (a && (a.hasAttribute('data-cal') || /(^|\.)cal\.com\//.test(a.href.replace(/^https?:\/\//, '')))) {
      track('book_call_click', { cta, page });
      track('outbound_calcom', { cta, page });
    }
    if (a && (a.hasAttribute('data-audit-pay') || /\/audit\/?(#|$)/.test(a.pathname + a.hash))) track('audit_cta_click', { cta, page });
    if (a && a.closest('#menu-lang')) track('language_switch', { to: a.getAttribute('hreflang') || a.pathname, page });
    if (a && a.hasAttribute('data-checklist-download')) track('checklist_download', { form_name: 'thanks', page });
    if (cta) track('cta_click', { cta, page });
  });
}

function initPlanView() {
  const cards = document.querySelectorAll('.tier[data-plan]');
  if (!cards.length || !('IntersectionObserver' in window)) return;
  const seen = new Set();
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      const plan = en.target.dataset.plan;
      if (!en.isIntersecting || seen.has(plan)) return;
      seen.add(plan);
      track('pricing_plan_view', { plan, page: location.pathname });
      io.unobserve(en.target);
    });
  }, { threshold: 0.6 });
  cards.forEach((c) => io.observe(c));
}

function initSlide() {
  const box = document.querySelector('[data-slide]');
  if (!box || !window.matchMedia('(min-width: 900px) and (pointer: fine)').matches) return;
  const key = 'kx-slide';
  try { if (sessionStorage.getItem(key)) return; } catch (e) { }
  const remember = () => { try { sessionStorage.setItem(key, '1'); } catch (e) { } };
  const show = () => {
    window.removeEventListener('scroll', onScroll);
    box.hidden = false;
    requestAnimationFrame(() => box.classList.add('is-in'));
  };
  const onScroll = () => {
    const doc = document.documentElement;
    if ((window.scrollY + window.innerHeight) / doc.scrollHeight >= 0.6) show();
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  box.querySelector('[data-slide-close]').addEventListener('click', () => { box.hidden = true; remember(); });
  box.querySelector('form').addEventListener('submit', remember);
}

function initThanks() {
  const from = new URLSearchParams(location.search).get('f');
  document.querySelectorAll('[data-thanks-block]').forEach((block) => {
    if (block.dataset.thanksBlock === from) block.hidden = false;
  });
}

function initConsent() {
  const box = document.querySelector('[data-consent]');
  if (!box) return;
  const html = document.documentElement;
  const show = (focus) => {
    box.hidden = false;
    html.classList.add('consent-open');
    html.style.setProperty('--consent-h', box.offsetHeight + 'px');
    if (focus) box.querySelector('button').focus();
  };
  const hide = () => {
    box.hidden = true;
    html.classList.remove('consent-open');
  };
  const clearGA = () => {
    document.cookie.split(';').map((c) => c.split('=')[0].trim()).filter((n) => n.startsWith('_ga')).forEach((n) => {
      [location.hostname, '.' + location.hostname.replace(/^www\./, '')].forEach((d) => {
        document.cookie = n + '=; Max-Age=0; path=/; domain=' + d;
      });
      document.cookie = n + '=; Max-Age=0; path=/';
    });
  };
  box.querySelectorAll('[data-consent-choice]').forEach((b) => b.addEventListener('click', () => {
    const v = b.dataset.consentChoice;
    try { localStorage.setItem('kx-consent', JSON.stringify({ v, t: Date.now() })); } catch (e) { }
    window.kxConsent = v;
    if (v === 'granted') window.kxLoadGA();
    else {
      if (typeof window.gtag === 'function') window.gtag('consent', 'update', { analytics_storage: 'denied' });
      clearGA();
    }
    hide();
  }));
  document.querySelectorAll('[data-consent-open]').forEach((b) => b.addEventListener('click', () => show(true)));
  if (!window.kxConsent) show(false);
}

function initBookBar() {
  const bar = document.querySelector('[data-bookbar]');
  const hero = document.querySelector('main > section, main > article > header');
  const ends = [...document.querySelectorAll('.site-footer, .cta-band')];
  if (!bar || !hero || !('IntersectionObserver' in window)) return;
  let pastHero = false;
  const seen = new Set();
  const set = () => bar.classList.toggle('is-on', pastHero && !seen.size);
  new IntersectionObserver((es) => { pastHero = !es[0].isIntersecting && es[0].boundingClientRect.top < 0; set(); }).observe(hero);
  const io = new IntersectionObserver((es) => { es.forEach((e) => (e.isIntersecting ? seen.add(e.target) : seen.delete(e.target))); set(); });
  ends.forEach((el) => io.observe(el));
}

function initVisuals() {
  const vx = [...document.querySelectorAll('.vx')];
  if (!('IntersectionObserver' in window) || reduceMotion) {
    vx.forEach((v) => v.classList.add('is-in', 'is-on'));
    return;
  }
  const typeIn = (el, delay) => {
    el.style.setProperty('--type-delay', delay + 'ms');
    el.classList.add('is-typing');
  };
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    const v = e.target;
    v.classList.toggle('is-on', e.isIntersecting);
    if (e.isIntersecting && !v.classList.contains('is-in')) {
      v.classList.add('is-in');
      v.querySelectorAll('[data-type]').forEach((el) => typeIn(el, parseInt(el.dataset.type, 10) || 300));
    }
  }), { rootMargin: '0px 0px 15% 0px', threshold: 0 });
  vx.forEach((v) => io.observe(v));
}

function initScroll() {
  const scrub = [...document.querySelectorAll('[data-scrub]')];
  const para = window.matchMedia('(pointer: fine)').matches ? [...document.querySelectorAll('[data-parallax]')] : [];
  const sda = window.CSS && CSS.supports('animation-timeline: view()');
  const depth = reduceMotion || sda ? [] : [...document.querySelectorAll('.section-head[data-n], .fes-band > .vid-bg, .vid-band .vid-bg')];
  if (depth.length) root.classList.add('no-sda');
  const marquees = reduceMotion ? [] : [...document.querySelectorAll('.marquee')];
  if (reduceMotion || !('IntersectionObserver' in window)) {
    scrub.forEach((el) => el.style.setProperty('--p', '1'));
    return;
  }
  const live = new Set();
  const io = new IntersectionObserver((es) => es.forEach((e) => (e.isIntersecting ? live.add(e.target) : live.delete(e.target))));
  scrub.concat(para, depth).forEach((el) => io.observe(el));
  let raf = 0, lastY = scrollY, rev = false;
  const tick = () => {
    raf = 0;
    const vh = innerHeight;
    const y = scrollY;
    if (marquees.length && Math.abs(y - lastY) > 2) {
      const up = y < lastY;
      if (up !== rev) { rev = up; marquees.forEach((m) => m.classList.toggle('is-rev', up)); }
    }
    lastY = y;
    live.forEach((el) => {
      const r = el.getBoundingClientRect();
      if (el.dataset.scrub !== undefined) {
        const pin = el.dataset.scrub === 'pin';
        const p = pin ? -r.top / Math.max(1, r.height - vh) : (vh - r.top) / (vh + r.height);
        el.style.setProperty('--p', Math.min(1, Math.max(0, p)).toFixed(3));
      }
      if (el.dataset.parallax !== undefined) {
        const k = parseFloat(el.dataset.parallax) || 0.08;
        el.style.transform = `translate3d(0,${((r.top + r.height / 2 - vh / 2) * -k).toFixed(1)}px,0)`;
      }
      if (depth.includes(el)) {
        const p = Math.min(1, Math.max(0, (vh - r.top) / (vh + r.height)));
        if (el.classList.contains('vid-bg')) el.style.setProperty('--dbg', `${(-40 + 80 * p).toFixed(1)}px`);
        else el.style.setProperty('--orn', `${(40 - 80 * p).toFixed(1)}px`);
      }
    });
  };
  const req = () => { if (!raf) raf = requestAnimationFrame(tick); };
  addEventListener('scroll', req, { passive: true });
  addEventListener('resize', req);
  req();
}

function initBands() {
  const bands = document.querySelectorAll('.fes-band, [data-band]');
  if (!bands.length) return;
  if (reduceMotion || !('IntersectionObserver' in window)) { bands.forEach((b) => b.classList.add('is-revealed')); return; }
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    e.target.classList.add('is-revealed');
    io.unobserve(e.target);
  }), { rootMargin: '0px 0px -25% 0px' });
  bands.forEach((b) => io.observe(b));
}

function afterPaint(fn) {
  const go = () => setTimeout(() => (window.requestIdleCallback || setTimeout)(fn), 200);
  if (document.readyState === 'complete') go(); else addEventListener('load', go, { once: true });
}

function initAnimVisibility() {
  document.addEventListener('visibilitychange', () => root.classList.toggle('tab-hidden', document.hidden));
  const els = document.querySelectorAll('[data-anim]');
  if (!('IntersectionObserver' in window)) { els.forEach((e) => e.classList.add('is-visible')); return; }
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => e.target.classList.toggle('is-visible', e.isIntersecting));
  });
  els.forEach((e) => io.observe(e));
}

function initStory() {
  const vis = document.querySelector('[data-story]');
  const steps = document.querySelectorAll('[data-step]');
  if (!vis || !steps.length || !('IntersectionObserver' in window)) return;
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      vis.dataset.active = e.target.dataset.step;
      steps.forEach((s) => s.classList.toggle('is-active', s === e.target));
    });
  }, { rootMargin: '-45% 0px -45% 0px' });
  steps.forEach((s) => io.observe(s));
}

function initCalc() {
  const form = document.querySelector('[data-calc]');
  if (!form) return;
  const lang = document.documentElement.lang;
  const fmt = new Intl.NumberFormat(lang === 'ar' ? 'ar-MA' : lang === 'fr' ? 'fr-FR' : 'en-IE', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 });
  const num = (el) => { const n = parseFloat(el.value); return isFinite(n) && n > 0 ? n : 0; };
  const roles = [...form.querySelectorAll('[data-role]')];
  const plan = form.querySelector('[data-plan]');
  const inBar = document.querySelector('[data-bar=in]');
  const kxBar = document.querySelector('[data-bar=kx]');
  const out = document.querySelector('[data-calc-out]');
  const tpl = out.dataset.tpl;
  const run = () => {
    const inh = roles.reduce((a, r) => a + num(r), 0);
    const kx = num(plan);
    const max = Math.max(inh, kx, 1);
    inBar.querySelector('i').style.setProperty('--v', (inh / max).toFixed(3));
    kxBar.querySelector('i').style.setProperty('--v', (kx / max).toFixed(3));
    inBar.querySelector('[data-val]').textContent = fmt.format(inh);
    kxBar.querySelector('[data-val]').textContent = fmt.format(kx);
    out.firstChild.textContent = tpl.replace('{d}', fmt.format(inh - kx));
  };
  form.addEventListener('input', run);
  form.addEventListener('change', () => track('Calculator', { plan: plan.value }));
  run();
}

const calLang = () => ({ en: 'en', fr: 'fr', ar: 'ar' })[document.documentElement.lang] || 'en';
const calConfig = () => ({ theme: currentTheme(), layout: 'month_view', lng: calLang() });

function loadCal() {
  if (window.__calP) return window.__calP;
  window.__calP = new Promise((resolve, reject) => {
    (function (C, A, L) {
      const p = (a, ar) => a.q.push(ar);
      const d = C.document;
      C.Cal = C.Cal || function () {
        const cal = C.Cal; const ar = arguments;
        if (!cal.loaded) {
          cal.ns = {}; cal.q = cal.q || [];
          const sc = d.createElement('script'); sc.src = A; sc.async = true;
          sc.onload = () => resolve(C.Cal); sc.onerror = reject;
          d.head.appendChild(sc); cal.loaded = true;
        }
        if (ar[0] === L) {
          const api = function () { p(api, arguments); };
          const ns = ar[1]; api.q = api.q || [];
          if (typeof ns === 'string') { cal.ns[ns] = cal.ns[ns] || api; p(cal.ns[ns], ar); p(cal, ['initNamespace', ns]); } else p(cal, ar);
          return;
        }
        p(cal, ar);
      };
    })(window, 'https://app.cal.com/embed/embed.js', 'init');
    window.Cal('init', 'kx', { origin: 'https://cal.com' });
    window.Cal.ns.kx('ui', {
      theme: currentTheme(),
      cssVarsPerTheme: { light: { 'cal-brand': '#F2B035' }, dark: { 'cal-brand': '#F2B035' } },
      hideEventTypeDetails: false,
      layout: 'month_view',
    });
    setTimeout(() => reject(new Error('timeout')), 8000);
  });
  return window.__calP;
}

function initCal() {
  const desktop = window.matchMedia('(min-width: 900px) and (pointer: fine)');
  document.addEventListener('click', (e) => {
    const a = e.target.closest('a[data-cal]');
    if (!a || !desktop.matches || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    loadCal().then(() => {
      const q = new URL(a.href).searchParams;
      const utm = {};
      q.forEach((v, k) => { if (k.startsWith('utm_') || k === 'notes') utm[k] = v; });
      window.Cal.ns.kx('modal', { calLink: a.dataset.cal, config: { ...calConfig(), ...utm } });
    }).catch(() => { location.href = a.href; });
  });
  const inline = document.getElementById('cal-inline');
  if (!inline) return;
  const start = () => {
    if (inline.dataset.loaded) return;
    inline.dataset.loaded = '1';
    loadCal().then(() => {
      inline.innerHTML = '';
      window.Cal.ns.kx('inline', { elementOrSelector: '#cal-inline', calLink: inline.dataset.calLink, config: calConfig() });
    }).catch(() => { inline.dataset.failed = '1'; });
  };
  const btn = document.querySelector('[data-cal-load]');
  if (btn) btn.addEventListener('click', start);
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((en) => { if (en.some((x) => x.isIntersecting)) { start(); io.disconnect(); } }, { rootMargin: '300px' });
    io.observe(inline);
  }
}

function initPointerFx() {
  if (reduceMotion || !window.matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  const glow = document.createElement('div');
  glow.className = 'cursor-glow';
  glow.setAttribute('aria-hidden', 'true');
  document.body.appendChild(glow);
  let tx = innerWidth / 2, ty = innerHeight / 3, x = tx, y = ty, raf = 0;
  const loop = () => {
    x += (tx - x) * 0.12; y += (ty - y) * 0.12;
    glow.style.transform = `translate3d(${x}px,${y}px,0)`;
    raf = Math.abs(tx - x) + Math.abs(ty - y) > 0.5 ? requestAnimationFrame(loop) : 0;
  };
  window.addEventListener('pointermove', (e) => { tx = e.clientX; ty = e.clientY; if (!raf) raf = requestAnimationFrame(loop); }, { passive: true });
  document.querySelectorAll('.glass.card,.tier,.audience,.glass.step,.list-card,.sd').forEach((c) => {
    c.classList.add('tilt');
    c.addEventListener('pointermove', (e) => {
      const r = c.getBoundingClientRect();
      const px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
      c.style.setProperty('--mx', `${px * 100}%`); c.style.setProperty('--my', `${py * 100}%`);
      c.style.setProperty('--gx', `${e.clientX - r.left}px`); c.style.setProperty('--gy', `${e.clientY - r.top}px`);
      const max = 4;
      c.style.transform = `perspective(900px) rotateX(${(0.5 - py) * max}deg) rotateY(${(px - 0.5) * max}deg)`;
    });
    c.addEventListener('pointerleave', () => { c.style.transform = ''; });
  });
  document.querySelectorAll('.btn-primary, .btn-ghost, .btn-outline').forEach((b) => {
    b.addEventListener('pointerenter', (e) => {
      const r = b.getBoundingClientRect();
      b.style.setProperty('--ex', `${Math.round(((e.clientX - r.left) / r.width) * 100)}%`);
      b.style.setProperty('--ey', `${Math.round(((e.clientY - r.top) / r.height) * 100)}%`);
    });
    b.addEventListener('pointermove', (e) => {
      const r = b.getBoundingClientRect();
      const dx = Math.max(-8, Math.min(8, ((e.clientX - r.left) / r.width - 0.5) * 16));
      const dy = Math.max(-8, Math.min(8, ((e.clientY - r.top) / r.height - 0.5) * 12));
      b.style.transform = `translate(${dx.toFixed(1)}px,${dy.toFixed(1)}px)`;
    });
    b.addEventListener('pointerleave', (e) => {
      const r = b.getBoundingClientRect();
      b.style.setProperty('--ex', `${Math.round(((e.clientX - r.left) / r.width) * 100)}%`);
      b.style.setProperty('--ey', `${Math.round(((e.clientY - r.top) / r.height) * 100)}%`);
      b.style.transform = '';
    });
  });
  const links = document.querySelector('.nav-links');
  if (links) {
    const ind = document.createElement('span');
    ind.className = 'nav-ind';
    ind.setAttribute('aria-hidden', 'true');
    links.appendChild(ind);
    const moveTo = (el) => {
      if (!el) { ind.style.opacity = '0'; return; }
      const lr = links.getBoundingClientRect(), r = el.getBoundingClientRect();
      ind.style.opacity = '1';
      ind.style.transform = `translateX(${r.left - lr.left}px) scaleX(${r.width / 100})`;
    };
    const current = () => links.querySelector('[aria-current=page]');
    links.querySelectorAll('.nav-link').forEach((l) => l.addEventListener('pointerenter', () => moveTo(l)));
    links.addEventListener('pointerleave', () => moveTo(current()));
    requestAnimationFrame(() => moveTo(current()));
  }
}

function initPipeline() {
  document.querySelectorAll('[data-hp]').forEach((hp) => {
    const tabs = [...hp.querySelectorAll('[role=tab]')];
    const panel = hp.querySelector('[role=tabpanel]');
    let auto = !reduceMotion;
    let visible = false;
    let timer = 0;
    const schedule = () => {
      clearTimeout(timer);
      if (auto && visible) timer = setTimeout(() => {
        const i = tabs.findIndex((t) => t.getAttribute('aria-selected') === 'true');
        select(tabs[(i + 1) % tabs.length]);
      }, 7000);
    };
    const select = (tab, focus, user) => {
      tabs.forEach((t) => {
        const on = t === tab;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
      });
      hp.dataset.active = tab.dataset.src;
      panel.setAttribute('aria-labelledby', tab.id);
      hp.classList.remove('run');
      void hp.offsetWidth;
      hp.classList.add('run');
      if (focus) tab.focus();
      if (user) {
        auto = false;
        clearTimeout(timer);
        track('Source picker', { source: tab.dataset.src });
      } else schedule();
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => select(t, false, true));
      t.addEventListener('keydown', (e) => {
        if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
        e.preventDefault();
        const dir = document.documentElement.dir === 'rtl' ? -1 : 1;
        const step = (e.key === 'ArrowRight' ? 1 : -1) * dir;
        select(tabs[(i + step + tabs.length) % tabs.length], true, true);
      });
    });
    hp.addEventListener('pointerenter', () => clearTimeout(timer));
    hp.addEventListener('pointerleave', schedule);
    hp.addEventListener('focusin', () => clearTimeout(timer));
    if ('IntersectionObserver' in window) {
      new IntersectionObserver((es) => {
        visible = es[0].isIntersecting;
        if (visible) schedule(); else clearTimeout(timer);
      }, { threshold: 0.3 }).observe(hp);
    }
  });
}

function initFinder() {
  const f = document.querySelector('[data-finder]');
  if (!f) return;
  const tiers = document.querySelectorAll('.tier[data-plan]');
  const out = f.querySelector('[data-finder-out]');
  const val = (n) => (f.querySelector('input[name=' + n + ']:checked') || {}).value;
  const run = (first) => {
    const src = val('fsrc');
    const comp = val('fcomp');
    const goal = val('fgoal');
    const pub = val('fpub');
    const plan = src === 'many' || comp === 'own' || goal === 'category' || pub === 'cms' ? 'titan' : comp === 'quiet' && (goal === undefined || goal === 'test') ? 'ghost' : 'swarm';
    tiers.forEach((t) => t.classList.toggle('is-match', t.dataset.plan === plan));
    out.querySelectorAll('[data-why]').forEach((w) => { w.hidden = w.dataset.why !== plan; });
    f.querySelectorAll('[data-finder-book]').forEach((link) => {
      const u = new URL(link.href);
      u.searchParams.set('notes', 'Plan I am considering: ' + plan.toUpperCase());
      u.searchParams.set('utm_content', 'plan_' + plan);
      link.href = u.toString();
    });
    if (first === true) return;
    document.querySelectorAll('.tiers').forEach((g) => g.classList.add('has-match'));
    track('Plan finder', { plan });
  };
  f.addEventListener('change', () => run());
  run(true);
}

redirectLegacyPage();
initTheme();
initConsent();
initHeader();
initMenus();
initMobileMenu();
initReveal();
initPrefill();
initForms();
initAnimVisibility();
initVisuals();
initBookBar();
initScroll();
initPipeline();
initFinder();
initSlide();
initModules();
initThanks();
initBands();
const idle = window.requestIdleCallback || ((fn) => setTimeout(fn, 1));
[initStory, initCalc, initCal, initTracking, initPlanView, initTicks, initTyping, initHeroDepth].forEach((fn) => idle(() => fn()));
afterPaint(() => { initPointerFx(); initCursor(); root.classList.add('fx-on'); });
