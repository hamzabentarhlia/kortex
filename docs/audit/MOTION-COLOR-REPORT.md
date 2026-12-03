# Motion and colour report

Branch `echolith-motion`. Production (echolith.studio, GitHub Pages, Cloudflare DNS) was not touched: no DNS change, no change to `CNAME`, nothing merged.

## 1. Section rail

Root cause. The old home rail (`homenav.js`) was built from the `data-nav` sections only, 8 of about 20, so the highlighted item did not match the section on screen and the numbering skipped. Four IntersectionObservers toggled its visibility independently, which made it flicker and hid it through the whole 460vh how-it-works story. It also sat inside `<main>`, so it joined the page snapshot during view transitions and flew across the screen on navigation.

Fix (commit 674e07e). The rail is rebuilt as a direct child of `<body>` (`src/scripts/modules/rail.js`). It numbers every labelled section from 01 and runs a single IntersectionObserver over every section, the hero and a footer sentinel (`.rail-stop`, 35vh above the footer). The active item is the section crossing the viewport midline. It shows after the hero and hides at the footer. It has its own view-transition name and is excluded from the snapshot. It renders from 1440 px up only and is hidden without JS, with its links still in the HTML.

Assertions (`scripts/test-rail.mjs`, 46 passed, 0 failed). Home, home FR, how it works and an article, at 1440 and 1920, are each scrolled in 21 steps (0 to 100 percent). Every step asserts:
- exactly one active item, matching the section under the midline;
- the rail is inside the viewport whenever it is shown;
- the rail never intersects a card, figure, table or heading.

Also checked: rail hidden at the footer, keyboard Enter on an item scrolls there and moves focus to its heading, not rendered below 1440 px, hidden without JS. Recordings: `docs/audit/motion/rail/{home,home-fr,how-it-works,article}-{1440,1920}.webm` (home FR at 1440).

## 2. Zellige palette

Tokens are in `src/styles/tokens.css`. The light block is repeated under `@media (prefers-color-scheme: light){:root:not([data-theme])}`. Saffron #F2B035 is never used as text in light mode; light text accents use #8A5A00. Light saffron buttons carry a 1px inset edge of ink at 20 percent.

Regenerated in the Zellige grade:
- brand marks, icons, OG images and the checklist PDF;
- `manifest.json` theme colours and the `theme-color` metas;
- the WebGL stone shader and its still;
- the photo duotone (`.grade`);
- every clip and poster, in both themes.

The about page names the palette in EN and FR: "The colours come from the same city: the green tiles of Fès, the parchment of its manuscripts and saffron." / « Les couleurs viennent de la même ville : le vert des zelliges de Fès, le parchemin de ses manuscrits et le safran. »

Old values. `git grep -i -E "#(0A0B0C|0E0F11|17191C|22252A|2F6B47|57534E|8FD3A8|A8A29A|B8360A|E2D9CA|E6DECF|EDE6DA|F6F1E8|FF5A1F|FF7A47)\b" -- . ':!docs/**'` returns 0 lines. These are every Basalt and Limestone token, including #0E0F11, #EDE6DA, #FF5A1F and #B8360A. The rgb() forms of the old values also return 0 lines. The words basalt, limestone, molten and ember return 0 outside docs; two test labels that said "ember" now say "saffron". Inside `docs/`, the only hits are the previous rebrand brief (`docs/ECHOLITH_Rebrand_Master_Prompt.md`) and the previous report (`docs/audit/ECHOLITH-REPORT.md`). Both are historical records, left as written.

Contrast (`scripts/check-contrast.mjs`): 24 of 24 pairs pass. Lowest values:
- light accent-text on bg: 5.12;
- light ink-muted on surface-2: 5.08;
- dark ink-muted on surface-2: 5.63.

Screenshots of every template in both themes. Each file holds 375, 768, 1024, 1440 and 1920, with dark on the top row and light below.
- After: `docs/audit/motion-color/shots/<template>.jpg`.
- Before, the Basalt and Limestone palette: `docs/audit/echolith/shots/<template>.jpg`.

Templates (27): home, home-fr, how-it-works, pricing, audit, about, contact, proof, checklist, stone, stone-fr, blog, article, article-fr, glossary, term, compare, compare-page, solutions, audience, source, resources, teardown, privacy, thanks, login, notfound.

Layout run (`scripts/verify-echolith.mjs`, results in `docs/audit/motion-color/verify.json`): 270 of 270 combinations (27 templates, 2 themes, 5 widths). Each has zero horizontal scroll, no element past the viewport, no clipped heading and no page error.

## 3. Video

### Slots per page

| Page | Slot | Clip now | Source | Mode |
|---|---|---|---|---|
| Home EN/FR | Hero ambient layer | `ambient-stone` (stand-in for `film-chisel`) | Rendered in-house from the hero shader | Fades to 38 percent behind the stone after load + 600 ms; never while the WebGL stone runs |
| Home EN/FR | Method section | `pipeline-en` / `pipeline-fr` | `scripts/media/pipeline.html` | Scroll-scrubbed (requestVideoFrameCallback, `seeked` fallback) |
| Home EN/FR | What you receive | `deal-en` / `deal-fr` | `scripts/media/deal.html` | Loop |
| Home EN/FR | Asset cards (4) | `asset-article`, `asset-faq`, `asset-comparison`, `asset-post` | `scripts/media/asset.html` | Loop |
| Home EN/FR | Workspace section | `dashboard-en` / `dashboard-fr`, labelled Example | `scripts/media/dashboard.html` with demo data | Loop |
| Home EN/FR | Fès band | `ambient-stone` (stand-in for `film-zellige`) | In-house render | Loop, starts once the band is revealed |
| How it works EN/FR | Steps | `pipeline-en` / `pipeline-fr` | As above | Scroll-scrubbed |
| Pricing EN/FR | Under the hero | `dashboard-en` / `dashboard-fr`, labelled Example | As above | Loop |
| Audit EN/FR | Under the hero | `report-en` / `report-fr`, captioned as an illustrative, invented sample | The site's own sample report, `scripts/media/capture.mjs` | Loop |
| About EN/FR | Story band | `ambient-stone` (stand-in for `film-parchment`) | In-house render | Loop, starts once revealed |
| /stone/ EN/FR | Under the hero | `echo-en` / `echo-fr` | The site's own echo test, `capture.mjs` | Loop |
| Glossary EN/FR | Under the hero | `glossary-en` / `glossary-fr` | The site's own glossary flips, `capture.mjs` | Loop |
| Solutions index and 7 solutions pages, EN/FR | Under the hero | `pipeline-en` / `pipeline-fr` | As above | Loop |
| Blog index EN/FR | Featured cover | `asset-article` (stand-in for `film-lantern`) | In-house render | Loop |
| Solutions, how it works, audit, pricing, contact, resources | Band under the hero | `film-dusk-keys`, `film-plaster`, `film-fountain`, `film-saffron`, `film-cedar-door`, `film-loom` | Owner footage | Built only once the file exists in `media/owner/`; nothing renders before |

Owner swap. Run `scripts/encode-media.sh media/owner/<slot>.mp4 <slot>`, then `python3 src/build.py`. The encode writes AV1 and H.264 at 1080p and 720p plus AVIF, WebP and JPEG posters, and records the slot, credit, license and usage in `media/manifest.json`. The build then prefers the owner clip over the stand-in. The swap was exercised end to end and reverted. Shot list and ready prompts: `docs/media/SHOT-LIST.md`.

### Manifest

All loops are muted, `playsinline` and silent. Sizes are AV1 / H.264 in KB. Every clip has a light-theme render that the player swaps when the theme changes, and AVIF, WebP and JPEG posters.

| Clip | Files | Largest | Source |
|---|---|---|---|
| `ambient-stone` | 1080p 163 / 378, 720p 90 / 176 | 378 | `scripts/media/ambient.html`, `record.mjs` |
| `dashboard-en` | 1080p 272 / 264, 720p 173 / 153 | 272 | `scripts/media/dashboard.html`, demo data |
| `dashboard-fr` | 1080p 275 / 273, 720p 185 / 164 | 275 | same, `?lang=fr` |
| `asset-article` | 720p 16 / 28, 480p 14 / 18 | 28 | `scripts/media/asset.html?k=article` |
| `asset-faq` | 720p 17 / 34, 480p 14 / 20 | 34 | `asset.html?k=faq` |
| `asset-comparison` | 720p 19 / 33, 480p 15 / 18 | 33 | `asset.html?k=comparison` |
| `asset-post` | 720p 16 / 31, 480p 13 / 20 | 31 | `asset.html?k=post` |
| `pipeline-en` | 1080p 625 / 544, 720p 410 / 337 | 625 | `scripts/media/pipeline.html?lang=en` (GOP 6 for scrubbing) |
| `pipeline-fr` | 1080p 645 / 555, 720p 420 / 342 | 645 | `pipeline.html?lang=fr` |
| `deal-en` | 1080p 153 / 160, 720p 90 / 97 | 160 | `scripts/media/deal.html?lang=en` |
| `deal-fr` | 1080p 157 / 164, 720p 93 / 99 | 164 | `deal.html?lang=fr` |
| `echo-en` | 1080p 323 / 367, 720p 169 / 159 | 367 | /stone/ echo test, `capture.mjs` |
| `echo-fr` | 1080p 355 / 388, 720p 190 / 187 | 388 | /fr/stone/, `capture.mjs` |
| `glossary-en` | 1080p 348 / 305, 720p 169 / 145 | 348 | /glossary/, `capture.mjs` |
| `glossary-fr` | 1080p 366 / 306, 720p 183 / 153 | 366 | /fr/glossary/, `capture.mjs` |
| `report-en` | 1080p 438 / 484, 720p 244 / 286 | 484 | /audit/ sample report, `capture.mjs` |
| `report-fr` | 1080p 456 / 493, 720p 262 / 288 | 493 | /fr/audit/ sample report, `capture.mjs` |

No file exceeds 650 KB. Light variants are within a few KB of their dark twins.

### Checks (`scripts/test-video.mjs`, 86 passed, 0 failed, `docs/audit/motion/video-checks.json`)

- **One autoplay at a time.** 14 pages (home EN/FR, how it works, pricing, audit, about, /stone/, glossary, solutions index, B2B, podcast, FR creators, blog EN/FR) at 1440 and 375. Each page is scrolled in 25 steps and every autoplay slot is then centred in turn. Never more than one autoplaying video in the viewport. Every slot plays when centred. A slot that yields to a more central loop starts from its play button and takes the turn (logged under `yielded`: the four asset cards on the home row at 1440).
- **Scrub.** The home pipeline follows scroll progress monotonically (0, 0.8, 1.6 … 7.2 s over 11 steps), never plays on its own, and rewinds when scrolling back up.
- **Reduced motion and Save-Data.** The same 14 pages, each with `prefers-reduced-motion: reduce` and with `navigator.connection.saveData` true. Posters only, nothing plays, zero `.mp4` requests, no `<source>` left, no WebGL canvas, no page errors.

The local test server is now `scripts/serve.py`. It serves byte ranges like GitHub Pages. The earlier Python server did not, so Chromium could not seek and the scrub test read 0.

## 4. Motion

Full list with triggers, properties, durations and reduced-motion behaviour: `docs/audit/motion-inventory.md` (anything not listed there does not ship).

Added or changed in this pass:
- **Headings.** Section headings reveal word by word, each word with its own echo ghost.
- **Key phrase.** One italic saffron key phrase per page headline (the page's existing emphasised phrase) wipes in behind a 12 px soft edge. The italic face is preloaded wherever a key phrase is present.
- **Bands.** Bands open with a 700 ms clip-path reveal, and their video starts only once revealed. Chromium's IntersectionObserver applies the target's own clip-path, so bands start as a 1 px line that the observer can see.
- **Scroll depth.** Ornaments move at 1.1x and band backgrounds at 0.85x, 40 px at most, on a CSS `view()` timeline where supported and one rAF fallback elsewhere.
- **Cards.** Tilt is capped at 4 degrees with a saffron cursor glow; images scale to 1.04 over 600 ms.
- **Buttons.** A magnetic pull capped at 8 px and a saffron fill that sweeps in from the entry point and out toward the exit point.
- **Marquee.** One marquee per page (the stack strip); the home engines marquee became a static row. It reverses with scroll direction and pauses on hover.
- **Counters and charts.** Odometer counters roll per digit. Chart and diagram lines draw with clip-path.
- **Cursor ring.** Verbs Drag, Play, Pause, Open and Read (FR Glisser, Lecture, Pause, Ouvrir, Lire); excluded over scrubbed video.
- **View Transitions.** A 300 ms wipe over parchment or malachite, the header wordmark morphs (opacity, blur, scaleX), and the rail is excluded.
- **Load order.** No preloader. Cursor ring, glow, magnetic buttons, the shader and the hero video start after load and idle.

Property audit. Every `stroke-dashoffset` animation was removed:
- chart lines, audience icons, the demo line, the story crack, checks and links now draw with clip-path;
- proof step rings turn in with transform and opacity;
- two unused dashoffset keyframes were deleted.

`git grep dashoffset -- src` now returns 0 lines. Everything animated is transform, opacity, clip-path or filter.

Reduced motion (`verify-echolith.mjs`). Home, how it works and pricing were each scrolled end to end. Each run shows no running transform, translate, scale, rotate or clip-path animation, no playing video, no WebGL, no live story and no cursor ring.

## 5. Performance

Lighthouse 12.6 mobile (simulated throttling), served gzipped by `scripts/serve.py`.

| Page | Before (single run) | After (median) | After runs | LCP before → after | TBT before → after | CLS after (median) | Accessibility | Best practices | SEO |
|---|---|---|---|---|---|---|---|---|---|
| Home | 84 | 90 | 12 | 2.4 → 2.55 s | 520 → 258 ms | 0 | 100 | 100 | 100 |
| Pricing | 100 | 95.5 | 14 | 1.6 → 2.0 s | 40 → 129 ms | 0 | 100 | 100 | 100 |
| Article (anatomy of a cited page) | 99 | 99 | 3 | 1.7 → 1.8 s | 80 → 0 ms | 0 | 100 | 100 | 100 |

All three meet the targets: home 85+, other templates 90+, accessibility 100.

CLS:
- The article measured 0.118 on every run until the italic display face was preloaded (commit 4f7bad1); it is now 0.
- Across 26 home and pricing runs after that fix, the median is 0. Three runs (two home, one pricing) logged a single shift of about 0.7 at roughly 300 ms.
- The home outlier's trace marks that shift `had_recent_input: true`, at the moment Lighthouse applies its device emulation.
- Playwright loads at the same viewport, with 4x CPU throttling and slow-network emulation, measure 0 to 0.002 across 6 runs. Chrome's own CLS metric (web-vitals, field data) excludes input-flagged shifts.
- Treat it as a measurement artefact, not a site shift.

JavaScript, gzip level 9:

| File | Before (bytes) | After (bytes) |
|---|---|---|
| site.js (every page) | 8,770 | 9,304 |
| video.js | 838 | 2,023 |
| rail.js (new, replaces homenav.js) | - | 988 |
| homenav.js (removed) | 1,040 | - |
| cursor.js | 926 | 1,018 |
| stone.js | 3,566 | 3,616 |
| echotest.js | 4,089 | 4,101 |
| 14 other modules, unchanged in scope | 13,935 | 14,073 |
| Total site-wide | 33,164 (32.4 KB) | 35,123 (34.3 KB) |

The budget is under 100 KB. Modules load lazily per page on `[data-module]` entering the viewport. Loaded after a full scroll:
- home 18.9 KB (site, stone, video, rail, cursor, demo, rowdrag);
- pricing 15.3 KB;
- /stone/ 16.1 KB;
- how it works 13.4 KB;
- article 12.3 KB.

Console errors: zero across the 270 layout combinations, the 86 video checks and every suite below.

Test suites on the final head: alive 46/46, layout 21/21, depth 74/74, interactive 47/47, funnel 22/22, rail 46/46, video 86/86, contrast 24/24.

## 6. Without JavaScript

Rendered with JavaScript disabled: home, home FR, how it works, pricing, /stone/ and the anatomy article. Every page keeps the same number of sections as with JS, at least 85 percent of the words, and no hidden heading or paragraph.

Raw HTML (served bytes, tags stripped) contains every key string:

| Page | Strings checked |
|---|---|
| Home | "What you say, set in stone.", "One recording becomes a month of answers", "Book a strategy call" |
| Home FR | « Ce que vous dites, gravé dans la pierre. », « Réserver » |
| Pricing | GHOST, SWARM, TITAN, €1,040, €2,500, €12,000 |
| How it works | "Human review" |
| About EN/FR | The colour line, in each language |
| Article | "The anatomy of a cited page" |

Copy, prices and claims are unchanged; the section-heading word split keeps the text node order, so `textContent` reads the same sentence.

## NEEDS_HUMAN

1. **Film the ten shots.** Film or generate them from `docs/media/SHOT-LIST.md`, save each as `media/owner/<slot>.mp4`, run `scripts/encode-media.sh media/owner/<slot>.mp4 <slot>` and then `python3 src/build.py`. Shots 1 to 4 replace live stand-ins; shots 5 to 10 add the six bands, which stay unbuilt until then.
2. **Approve Zellige.** Compare the after sheets in `docs/audit/motion-color/shots/` with the before sheets in `docs/audit/echolith/shots/`.
3. **Check the rail on your own screen** at 1440 px or wider, on home, how it works and an article, scrolling top to bottom and back.
4. **Review and merge** `echolith-motion`. Nothing was merged and production was not touched.
