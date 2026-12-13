# Imagery register

Every image file the built site shows is listed here. `node scripts/ai-tell-scan.mjs .` fails (T07) when an `<img>` or `<source>` in a built page points to a file that this register does not list.

## Rules for AI imagery

- Objects, materials and architecture only. No people, faces, text or logos.
- Never presented as a real place, client, result or proof. No caption names a real location.
- One slot per image. Article covers rotate through their pool.
- At most one full-bleed image per page, never in the same viewport as another full-bleed image or an autoplaying video.
- Checked at 100% zoom before use.
- Graded at render time by `scripts/media/images.py` (shadows toward `#0D2621`, highlights toward `#F3EEE3`, accent saturation held). The dark variant is about -0.6 EV with a vignette. Pages load only the variant for the active theme.
- The site says so on /about/: brand imagery is AI-generated; figures, results and screenshots are real or labelled as examples.

## AI-generated images

Source files arrive in `media/incoming/images/` (not committed) and are rebuilt with `node scripts/ingest-images.mjs`. Output is AVIF q50 at every width, WebP q75 up to 1024 px, one JPEG fallback at 640 px, and a 24 px placeholder inlined as a data URI. `media/images/` holds 9.26 MB of a 12 MB budget.

| File | Slot | Stands in for | Source | Date | Upscale | Variant sizes | 100% verdict |
|---|---|---|---|---|---|---|---|
| `media/images/pavilion-pool-*` | Home hero, dark mode, desktop and tablet | stone slab over sand ripples | owner-generated with Gemini | 2026-12-13 | Real-ESRGAN x4plus (ncnn, CPU Vulkan), then Lanczos to 1.71x | 21:9: AVIF 1600 px light 43, dark 36 KB; 14 files, 405 KB | pass: Real-ESRGAN removes the JPEG blocking; travertine texture slightly smoother, edges and water line clean |
| `media/images/spiral-dome-*` | Home hero on phones (dark mode), home signature frame, Open Graph cards | - | owner-generated with Gemini | 2026-12-13 | Lanczos 2.12x with unsharp mask (radius 1.6, 55%) | 9:16: AVIF 1024 px light 133, dark 112 KB; 10 files, 1036 KB<br>16:10: AVIF 1600 px light 90, dark 79 KB; 12 files, 587 KB | pass: tread edges hold at 100%, mild noise in the oculus |
| `media/images/ripple-pool-*` | /echo-test/ hero | - | owner-generated with Gemini | 2026-12-13 | Real-ESRGAN x4plus (ncnn, CPU Vulkan), then Lanczos to 2.12x | 4:5: AVIF 1600 px light 189, dark 161 KB; 12 files, 1014 KB | pass: Real-ESRGAN removes the JPEG blocking; ripple rings sharper, tile grout holds |
| `media/images/arcade-channel-*` | /method/ full-bleed band under the hero | - | owner-generated with Gemini | 2026-12-13 | Real-ESRGAN x4plus (ncnn, CPU Vulkan), then Lanczos to 1.71x | 21:9: AVIF 1600 px light 39, dark 33 KB; 14 files, 384 KB | pass: Real-ESRGAN removes the JPEG blocking; column edges clean, channel ripples hold |
| `media/images/layered-cube-*` | /pricing/ hero | - | owner-generated with Gemini | 2026-12-13 | Lanczos 2.50x with unsharp mask (radius 1.6, 55%) | 1:1: AVIF 1600 px light 124, dark 108 KB; 12 files, 724 KB | pass: glass layers and chisel marks hold |
| `media/images/skylight-pool-*` | Home engines and citation section | hanging green glass in a light beam | owner-generated with Gemini | 2026-12-13 | Lanczos 2.12x with unsharp mask (radius 1.6, 55%) | 4:5: AVIF 1600 px light 122, dark 102 KB; 12 files, 678 KB | pass: light shaft and tile grid clean |
| `media/images/fluted-glass-*` | /proof/ hero | - | owner-generated with Gemini | 2026-12-13 | Lanczos 2.50x with unsharp mask (radius 1.6, 55%) | 1:1: AVIF 1600 px light 104, dark 89 KB; 12 files, 563 KB | pass: flutes regular, no banding |
| `media/images/cistern-walkway-*` | /audit/ hero | brass mobile with green crystals | owner-generated with Gemini | 2026-12-13 | Lanczos 1.90x with unsharp mask (radius 1.6, 55%) | 16:9: AVIF 1600 px light 95, dark 78 KB; 12 files, 482 KB | pass: arches and walkway clean, deep shadows carry slight noise |
| `media/images/paper-sheets-*` | /about/, above the story section | - | owner-generated with Gemini | 2026-12-13 | Lanczos 1.90x with unsharp mask (radius 1.6, 55%) | 16:9: AVIF 1600 px light 82, dark 67 KB; 12 files, 353 KB | pass: fibre texture reads as paper, no artefacts |
| `media/images/lens-ledge-*` | /method/ steps, left of the pair | - | owner-generated with Gemini | 2026-12-13 | Lanczos 1.90x with unsharp mask (radius 1.6, 55%) | 16:9: AVIF 1024 px light 23, dark 18 KB; 10 files, 168 KB | pass: lens rings and tile edges clean, no text on the barrel |
| `media/images/microphone-paper-*` | /method/ steps, right of the pair | - | owner-generated with Gemini | 2026-12-13 | Lanczos 1.90x with unsharp mask (radius 1.6, 55%) | 16:9: AVIF 1024 px light 23, dark 19 KB; 10 files, 190 KB | pass: grille and brass stand clean, paper is blank |
| `media/images/rotunda-pool-*` | Final CTA band, dark mode only | lantern hammam, dark | owner-generated with Gemini | 2026-12-13 | Lanczos 1.71x with unsharp mask (radius 1.6, 55%) | 21:9: AVIF 1600 px dark 60 KB; 6 files, 167 KB | pass: shown dark-graded and contained only |
| `media/images/arch-amphitheatre-*` | /contact/ hero | - | owner-generated with Gemini | 2026-12-13 | Lanczos 2.29x with unsharp mask (radius 1.6, 55%) | 4:5: AVIF 1600 px light 154, dark 126 KB; 12 files, 777 KB | pass: steps and arch clean |
| `media/images/corridor-channel-*` | 404 hero | kintsugi-cracked stone block | owner-generated with Gemini | 2026-12-13 | Lanczos 1.90x with unsharp mask (radius 1.6, 55%) | 4:5: AVIF 1024 px light 71, dark 55 KB; 10 files, 498 KB | pass: perspective lines straight, sun flare soft |
| `media/images/sand-pour-*` | Article cover rotation | - | owner-generated with Gemini | 2026-12-13 | Lanczos 2.22x with unsharp mask (radius 1.6, 55%) | 3:2: AVIF 1600 px light 53, dark 46 KB; 12 files, 326 KB | pass: grain stream reads as sand, no smearing |
| `media/images/amphitheatre-water-*` | Article cover rotation; /solutions/ full-bleed band | - | owner-generated with Gemini | 2026-12-13 | Real-ESRGAN x4plus (ncnn, CPU Vulkan), then Lanczos to 1.71x | 3:2: AVIF 1600 px light 43, dark 37 KB; 12 files, 259 KB<br>21:9: AVIF 1600 px light 36, dark 30 KB; 14 files, 347 KB | pass with note: Real-ESRGAN removes the JPEG blocking; distant stairs stay stylised and read as texture at 21:9 and 3:2 |
| `media/images/courtyard-line-*` | Article cover rotation | - | owner-generated with Gemini | 2026-12-13 | Lanczos 1.90x with unsharp mask (radius 1.6, 55%) | 3:2: AVIF 1600 px light 98, dark 83 KB; 12 files, 483 KB | pass: green line and paving clean |

"Stands in for" names the subject in the slot map that the supplied set did not contain. The listed image fills that slot until the owner supplies the named subject.

### Supplied but not used

These files stay out of the repository.

- notebook, fountain pen and coffee by a zellige wall: stock-lifestyle cliché.
- arcade with a water channel opening to the sea: reads as a real landmark; not in the slot map.
- travertine courtyard with a bridge over a green pool: not in the slot map; 17 slots already filled.

## Other images

| File | Used on | Source | Date |
|---|---|---|---|
| `assets/img/founder-avatar-*` | Article bylines | Photograph of Hamza Bentarhlia, supplied by him | 2026-10-19 |
| `assets/img/founder-portrait-*` | /about/ | Photograph of Hamza Bentarhlia, supplied by him | 2026-10-19 |
| `assets/img/teardowns/pricing-calc-*` | /teardowns/our-pricing-page/ | Screenshots of this site's pricing calculator, with and without JavaScript | 2026-11-14 |
| `assets/img/stone/*` | Home hero in light mode (CSS background) | Rendered from the site's own stone shader by `scripts/render-stone.mjs` | 2026-12-01 |
| `assets/og/*` | Open Graph and social cards | Generated by `scripts/build-og-images.mjs` over `media/images/spiral-dome-16x10-dark-1600.avif` | 2026-12-13 |
| `assets/img/zellige.svg` | Footer and featured-tier texture (CSS mask) | Drawn in SVG for this site | 2026-12-13 |
