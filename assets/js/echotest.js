const T = {
  en: {
    words: (n) => `${n} word${n === 1 ? '' : 's'}`,
    empty: 'Paste at least one full sentence first.',
    names: ['Direct answer up top', 'Specific claims', 'Named sources', 'Numbers with context', 'Question-shaped headings'],
    verdict: ['Hard to quote as it stands. Start with the first fix below.', 'Some quotable parts. The fixes below would make it easier to repeat.', 'Easy to quote and easy to check. Keep the specifics up to date.'],
    st: { 2: 'Pass', 1: 'Partial', 0: 'Fix' },
    fix: [
      ['Your opening sentence works as an answer on its own.', 'Your opening sentence is long. Cut it to one clear statement under 35 words.', 'Open with the answer: one sentence that states something, before any context.'],
      ['Most sentences carry something checkable.', 'Some sentences are specific. Add a number, a date or a name to the vague ones.', 'Few sentences say anything checkable. Add numbers, dates and names.'],
      ['You attribute your claims.', 'One attribution found. Name the source of your other main claim.', 'No named source found. Say where each key claim comes from.'],
      ['Your numbers carry their units.', 'Some numbers stand alone. Say what each one counts.', 'No number with context found. Add one figure that a buyer can repeat.'],
      ['A heading asks what a buyer asks.', 'Add a heading phrased as the buyer’s question.', 'Add a heading phrased as the buyer’s question, such as "How often should we review suppliers?"'],
    ],
    filler: /^(in today'?s|in a world|have you ever|when it comes to|it'?s no secret|let'?s|imagine|are you|did you know)\b/i,
    qword: /^(how|what|why|when|which|who|where|can|should|is|are|does|do|will)\b/i,
    src: /\b(according to|data from|a (?:study|survey|report) (?:by|from)|research (?:by|from)|reported by|source:|cited in|published by|says|said)\b|https?:\/\/\S+|\((?:19|20)\d{2}\)/gi,
    unit: '%|percent|per cent|€|\\$|£|days?|weeks?|months?|years?|hours?|minutes?|min|clients?|customers?|users?|questions?|pages?|assets?|times|x|people|employees|suppliers?|orders?|sources?|engines?|words?|files?|failures?|kb|mb|ms',
    sample: 'How often should a mid-size manufacturer review its suppliers?\nReview critical suppliers every quarter and the rest once a year, with payment delays checked every month. According to our 2025 review of 300 supplier files, 41 percent of failures showed late payments at least 90 days before the missed delivery. Data from the same review shows that yearly audits caught 3 of those failures in time.',
  },
  fr: {
    words: (n) => `${n} mot${n > 1 ? 's' : ''}`,
    empty: "Collez d'abord au moins une phrase complète.",
    names: ['Réponse directe d’emblée', 'Affirmations précises', 'Sources nommées', 'Chiffres en contexte', 'Titres en forme de question'],
    verdict: ['Difficile à citer en l’état. Commencez par la première correction ci-dessous.', 'Certaines parties se citent. Les corrections ci-dessous les rendraient plus faciles à reprendre.', 'Facile à citer et à vérifier. Gardez les détails à jour.'],
    st: { 2: 'Validé', 1: 'Partiel', 0: 'À corriger' },
    fix: [
      ['Votre première phrase tient seule comme réponse.', 'Votre première phrase est longue. Ramenez-la à une affirmation claire de moins de 35 mots.', 'Commencez par la réponse : une phrase qui affirme quelque chose, avant le contexte.'],
      ['La plupart des phrases contiennent quelque chose de vérifiable.', 'Certaines phrases sont précises. Ajoutez un chiffre, une date ou un nom aux plus vagues.', 'Peu de phrases disent quelque chose de vérifiable. Ajoutez chiffres, dates et noms.'],
      ['Vous attribuez vos affirmations.', 'Une attribution trouvée. Nommez la source de votre autre affirmation principale.', 'Aucune source nommée. Dites d’où vient chaque affirmation clé.'],
      ['Vos chiffres ont leur unité.', 'Certains chiffres sont isolés. Dites ce que chacun compte.', 'Aucun chiffre en contexte. Ajoutez un chiffre qu’un acheteur peut reprendre.'],
      ['Un titre pose la question d’un acheteur.', 'Ajoutez un titre formulé comme la question de l’acheteur.', 'Ajoutez un titre formulé comme la question de l’acheteur, par exemple « À quelle fréquence revoir ses fournisseurs ? »'],
    ],
    filler: /^(de nos jours|aujourd'hui|dans un monde|vous êtes-vous déjà|à l'heure où|il est indéniable|imaginez|saviez-vous)\b/i,
    qword: /^(comment|quel|quelle|quels|quelles|pourquoi|quand|qui|où|combien|faut-il|est-ce|peut-on|doit-on|à quelle|quelle est)\b/i,
    src: /\b(selon|d'après|une étude (?:de|du|d')|une enquête (?:de|du)|données (?:de|du|d')|rapport (?:de|du)|publié par|source\s?:|indique|explique)\b|https?:\/\/\S+|\((?:19|20)\d{2}\)/gi,
    unit: '%|pour cent|€|\\$|£|jours?|semaines?|mois|ans|années?|heures?|minutes?|min|clients?|utilisateurs?|questions?|pages?|contenus?|fois|x|personnes|salariés|fournisseurs?|commandes?|sources?|moteurs?|mots?|dossiers?|défaillances?|ko|mo|ms',
    sample: "À quelle fréquence une PME industrielle doit-elle revoir ses fournisseurs ?\nRevoyez les fournisseurs critiques chaque trimestre et les autres une fois par an, avec un suivi mensuel des retards de paiement. Selon notre revue de 300 dossiers fournisseurs en 2025, 41 % des défaillances montraient des retards de paiement au moins 90 jours avant la livraison manquée. Les données de la même revue montrent que les audits annuels n'en ont repéré que 3 à temps.",
  },
};

const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

function score(text, t) {
  const lines = text.split(/\n+/).map((l) => l.trim()).filter(Boolean);
  const heads = lines.filter((l) => /^#{1,6}\s/.test(l) || (l.split(/\s+/).length <= 14 && !/[.!:;]$/.test(l) && (l.endsWith('?') || t.qword.test(l.replace(/^#+\s*/, '')))));
  const prose = lines.filter((l) => !heads.includes(l)).join(' ');
  const sentences = prose.match(/[^.!?]+[.!?]+|[^.!?]+$/g)?.map((s) => s.trim()).filter((s) => s.split(/\s+/).length > 2) || [];
  const first = sentences[0] || '';
  const fw = first.split(/\s+/).filter(Boolean).length;
  const ans = !first ? 0 : first.endsWith('?') || t.filler.test(first) ? 0 : fw >= 6 && fw <= 35 ? 2 : fw > 35 ? 1 : 0;
  const numUnit = new RegExp(`(?:\\d[\\d.,]*(?:\\s|\u202f|\u00a0)?(?:${t.unit})(?![\\wÀ-ÿ])|(?:€|\\$|£)\\s?\\d[\\d.,]*)`, 'gi');
  const ctxNums = prose.match(numUnit) || [];
  const allNums = prose.match(/\d[\d.,]*/g) || [];
  const years = prose.match(/\b(?:19|20)\d{2}\b/g) || [];
  const bare = Math.max(0, allNums.length - ctxNums.length - years.length);
  const nums = ctxNums.length && bare <= 1 ? 2 : ctxNums.length ? 1 : 0;
  const specific = sentences.filter((s) => /\d/.test(s) || /\s[A-ZÀ-Ý][\wÀ-ÿ'-]+/.test(s.slice(1))).length;
  const ratio = sentences.length ? specific / sentences.length : 0;
  const spec = ratio >= 0.4 ? 2 : ratio >= 0.2 ? 1 : 0;
  const srcHits = prose.match(t.src) || [];
  const src = srcHits.length >= 2 ? 2 : srcHits.length === 1 ? 1 : 0;
  const q = heads.some((h) => h.endsWith('?') || t.qword.test(h.replace(/^#+\s*/, ''))) ? 2 : 0;
  return { results: [ans, spec, src, nums, q], first, heads, numUnit, words: text.split(/\s+/).filter(Boolean).length, sentences };
}

function mark(text, r, t) {
  let html = esc(text);
  if (r.first) {
    const f = esc(r.first);
    const i = html.indexOf(f);
    if (i >= 0) html = html.slice(0, i) + '\u0001' + f + '\u0002' + html.slice(i + f.length);
  }
  html = html.replace(new RegExp(t.src.source, 'gi'), (m) => `<mark class="et-k-src">${m}</mark>`);
  html = html.replace(new RegExp(r.numUnit.source, 'gi'), (m) => `<mark class="et-k-num">${m}</mark>`);
  r.heads.forEach((h) => { html = html.replace(esc(h), `<mark class="et-k-q">${esc(h)}</mark>`); });
  return html.replace('\u0001', '<span class="et-k-ans">').replace('\u0002', '</span>').replace(/\n/g, '<br>');
}

export function init(form) {
  const t = T[form.dataset.lang] || T.en;
  const ta = form.querySelector('textarea');
  const out = form.querySelector('[data-et-out]');
  const next = document.querySelector('[data-et-next]');
  const count = form.querySelector('[data-et-count]');
  const upd = () => { count.textContent = t.words(ta.value.split(/\s+/).filter(Boolean).length); };
  ta.addEventListener('input', upd);
  upd();
  form.querySelector('[data-et-sample]').addEventListener('click', () => { ta.value = t.sample; upd(); form.requestSubmit(); });
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const text = ta.value.trim();
    if (!/[A-Za-zÀ-ÿ]{2,}.*[.!?]|[A-Za-zÀ-ÿ]{2,}(\s+\S+){5,}/s.test(text)) { ta.setCustomValidity(t.empty); ta.reportValidity(); setTimeout(() => ta.setCustomValidity(''), 2000); return; }
    const r = score(text, t);
    const total = r.results.reduce((a, b) => a + b, 0);
    form.querySelector('[data-et-score]').textContent = total;
    form.querySelector('[data-et-verdict]').textContent = t.verdict[total >= 8 ? 2 : total >= 5 ? 1 : 0];
    const order = r.results.map((v, i) => [v, i]).sort((a, b) => a[0] - b[0]);
    form.querySelector('[data-et-checks]').innerHTML = order.map(([v, i]) => `<li class="et-c et-c-${v}"><span class="et-st">${t.st[v]}</span><b>${t.names[i]}</b><span>${t.fix[i][2 - v]}</span></li>`).join('');
    form.querySelector('[data-et-mark]').innerHTML = mark(text, r, t);
    const first = (text.trim().split(/(?<=[.!?])\s/)[0] || '').slice(0, 160);
    const box = form.querySelector('[data-et-mark]');
    if (first && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
      const g = document.createElement('p');
      g.className = 'et-echo';
      g.setAttribute('aria-hidden', 'true');
      g.dataset.g = first;
      g.textContent = first;
      box.prepend(g);
    }
    out.hidden = false;
    if (next) next.hidden = false;
    if (window.kxTrack) window.kxTrack('echo_test', { score: total });
    out.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
  });
}
