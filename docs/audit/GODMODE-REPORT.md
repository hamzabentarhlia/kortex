# Godmode v2 report

Branch `echolith-god`, 2026-12-13. Not merged. DNS, CNAME, Cloudflare, Pageclip and Cal.com endpoints untouched.

## Gates

| Check | Result | Evidence |
|---|---|---|
| `node scripts/ai-tell-scan.mjs .` | 0 fail, 0 warn, 233 HTML and 1 CSS scanned, exit 0 | Baseline in `docs/audit/BASELINE-SCAN.txt` |
| `python3 scripts/contrast.py` | Pass, exit 0 | `docs/audit/CONTRAST.md` |
| Orphan check `scripts/orphans.py` | 156 indexable pages, 0 orphans, 0 pages under 3 in-content sibling links | Run on the built site |
| Lighthouse mobile: home | Performance 99, Accessibility 100, Best Practices 100, SEO 100. LCP 1.95 s, CLS 0, TBT 0 ms | `docs/audit/godmode/lighthouse.json` |
| Lighthouse mobile: pricing | 98 / 100 / 100 / 100. LCP 1.65 s, CLS 0.002, TBT 156 ms (two re-runs: 100, TBT 9 and 11 ms) | same |
| Lighthouse mobile: article | 99 / 100 / 100 / 100. LCP 1.8 s, CLS 0.001, TBT 0 ms | same |
| Lighthouse mobile: contact | 99 / 100 / 100 / 100. LCP 1.7 s, CLS 0, TBT 0 ms | same |
| axe-core 4.10.3 | 0 violations on 12 page types x EN/FR x light/dark x 375 and 1280 px | `docs/audit/godmode/axe-matrix.json` |
| Playwright matrix | 192 full-page shots (12 pages, 4 widths, 2 languages, 2 themes) in `.audit/after/`. 0 console errors and 0 failed requests from the site. The only failures are `app.cal.com/embed/embed.js` on /contact/, blocked by this sandbox's network | same |
| JS weight | 33 KB gzip in total across all modules, site.js 7.8 KB; shader `stone.js` 3.6 KB, lazy | `assets/js/` |
| CSS weight | 16.6 KB gzip, plus inline critical CSS | `assets/css/site.css` |
| Touch targets | Every control at 375 px is at least 44 px, except the off-screen honeypot input | Playwright check on 10 pages |
| JSON-LD | Organization, WebSite, Service, Offer, Person, BlogPosting, BreadcrumbList, FAQPage, VideoObject (32, with Clip chapters) and DefinedTermSet all present and parse. BlogPosting and VideoObject required fields complete | Built pages |

Lighthouse ran against `scripts/serve.py --gzip`, because production serves compressed text. Without gzip the same pages scored 91 to 94.

## Video inventory

| Video | Length | Where | Notes |
|---|---|---|---|
| `ambient-stone` (+ light) | 8 s seamless loop from the shader | Home hero | Decorative, fallback for `film-chisel` |
| `walk-pipeline-{en,fr}` (+ light) | 16 s | Solutions, segment and from-* pages | Pipeline diagram at half speed |
| `dashboard-{en,fr}` (+ light) | 15 s, 3 chapters | /method/ first-month section | Demo data, 5 engine columns |
| `echo-{en,fr}` (+ light) | 14 s, 3 chapters | /echo-test/, /resources/ | Real page recording |
| `calc-{en,fr}` (+ light) | 15 s, 3 chapters | /resources/ | Real calculator, three sliders |
| Founder explainer slot | 60 to 90 s, owner footage | /about/ | Shows a designed "In preparation" state with the outline. Captions EN/FR, chapters, transcript and VideoObject switch on when `scripts/ingest-media.mjs` finds the files |
| 12 film shots | `data/shots.json`, `docs/media/SHOT-LIST.md` | Bands under heroes | Each shot has a prompt, a duration, a loop cut, a 0.6 s crossfade and a slot. Ingest tested with a synthetic clip, then reverted |

All files are under 2.5 MB and use `preload="none"`. `media/` holds 43.7 MiB of 45. Owner masters in `media/owner/` are git-ignored and are not counted.

## Decisions recorded

| Topic | Decision |
|---|---|
| Type | Instrument Serif for display, Hanken Grotesk for body, JetBrains Mono 500 for labels. Instrument Serif is narrow and reads like an inscription, and it holds long French headlines. Fraunces wrapped awkwardly; Newsreader is too wide |
| Icons | 14 drawn icons: arrow, check, minus, plus, x, chevron, menu, play, pause, contrast, doc, video, mic, search. Other names are aliases of these |
| Saffron | Used only for primary buttons, one key phrase per headline and chart 1. In light mode, `--accent-text` on `--surface-2` (4.47:1) is limited to large text. axe finds 0 colour-contrast issues |
| Motion | Four verbs: Carve, Trace, Echo, Settle. Animations use transform, opacity and clip-path only. Reduced motion, Save-Data and hidden-tab cases are covered (`docs/design/MOTION-LANGUAGE.md`) |
| Scanner | Since the baseline: skips Google verification files; engine names from `data/engines.json` no longer trip the F09 tool-name rule |
| Content | Six new articles in EN and FR. All 18 cited URLs fetched on 2026-12-13 and listed in `docs/content/FACTS.md`. Fit and "not a fit" blocks on pricing, the audit and the B2B, creator and e-commerce pages |
| kortexlab.me | From `docs/audit/KORTEXLAB-CURL.txt`: apex, www and /pricing/ return 301 to echolith.studio, with the path kept |

## Known gaps

| Gap | Note |
|---|---|
| No 12-column grid | Layouts use named split and stack patterns |
| Band invert kept | The inverted band from earlier passes stays as is |
| Pricing hero | No primary button in the hero itself; the plans sit directly below |
| Frozen animation delays | Diagram keyframes run for 1 ms with fill, so they show their final state |
| Reduced motion | `animation:none` can leave an element at its starting opacity if a future rule sets opacity inside a keyframe |
| Media budget | 1.3 MiB headroom. The 12 film shots and two explainer files will not fit together: drop the light variants of the walkthroughs, or the 1080p tier, when the footage arrives |
| Scroll scrub | The home signature section reveals text only while it scrolls through. Full-page screenshots catch it mid-scrub |
| Lab only | INP is approximated by TBT. Field data comes after launch |

## NEEDS_HUMAN

1. F13 billing and VAT note on /pricing/ (EUR, USD invoice on request, VAT on the quote)
2. F08 engine list in `data/engines.json` (ChatGPT, Perplexity, Gemini, Claude, Google AI Overviews)
3. Run 1 (F11): no run file in `data/runs/`, so /proof/ shows the method and "Run 1 scheduled"
4. External profile links pointing to echolith.studio
5. Founder photo and explainer footage (`founder-explainer-{en,fr}` plus `.vtt` files in `media/incoming/`)
6. Stripe Payment Link for the EUR 490 audit
7. Shot files for `media/incoming/` (12 slots in `docs/media/SHOT-LIST.md`)
8. Unverifiable REEL items: the REEL section of the brief was empty
9. Question count of the monthly check (the number was removed)
10. The audit's 5-business-day turnaround
11. Annual pricing (20% below monthly on the old site, not shown)
12. `data/studio.json` "updated" is empty
13. Cloudflare redirect /how-it-works/ to /method/
14. Glossary merge of 10 terms (25 to 15)
15. Explainer `planned_week` in `data/explainer.json`
16. Date of the 13 Dec changelog entry in `data/citations.json`: the changes go live only when the owner merges
