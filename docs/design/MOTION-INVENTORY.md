# Motion inventory

Every remaining animation has one row. Purpose test: what does it explain or guide? An animation with no answer was removed.

| # | Animation | Verb | Where | Trigger | What it explains or guides |
|---|---|---|---|---|---|
| 1 | Section heading carve | Carve | `main .section-head` below the fold | First view | Marks where a new argument starts |
| 2 | Figure carve | Carve | `main .vx` below the fold | First view | Separates a diagram from the prose that introduces it |
| 3 | Step list carve, staggered | Carve | `.reveal-group` | First view | Reads the steps in order |
| 4 | Home signature sequence | Trace, Settle | `/` `.sig[data-scrub=pin]` | Scroll position | Shows one recording becoming four kinds of asset, each with its own slot |
| 5 | Signature shard and scrub bar | Trace | `.sig-shard`, `.sig-scrub` | Scroll position | Ties each asset back to the timeline of the source video |
| 6 | Method story link | Trace | `/method/` `sy-link` | Step change | Connects one stage of the pipeline to the next |
| 7 | Section rail | Trace | Rail pages at 1440 px and wider | Scroll position | Shows where you are in a long page |
| 8 | Scroll progress thread | Trace | Top of every page | Scroll position | How much of the page remains |
| 9 | Hero echo | Echo | `h1 .hw[data-g]` on home | Once on load | The brand idea: what you say is repeated |
| 10 | Echo test result | Echo | `/echo-test/` `.et-echo` | Running the test | Your first sentence is echoed once: the sentence an engine would lift |
| 11 | Button press | Settle | `.btn:active` | Press | Confirms the press |
| 12 | Calculator selection | Settle | `.co-ours.is-settle` | Changing an input | Confirms which row changed |
| 13 | Tier selection | Settle | `.tier:active` | Press | Confirms the chosen plan |
| 14 | Theme switch | Settle | View transition on the wordmark | Toggle | The page changed theme, not content |
| 14b | Field label settle | Settle | `.field:focus-within label` (contact, audit, checklist forms) | Focus | Shows which field is active |
| 15 | Consent banner entry | Settle | `.consent` | First visit | Draws the eye once to a choice that needs an answer |
| 16 | Video autoplay, one at a time, muted | none (media) | `video.js` | In view, paused when out of view | Shows the real UI instead of describing it |
| 17 | Hero echo-stone shader | Echo | Home hero, lazy, skipped on Save-Data and reduced motion | Idle after load | The stone the name refers to; the poster is the fallback |

## Frozen at final state (1 ms, `both` fill)

These are diagram loops and entrances from earlier passes. They now render static. The keyframe names were kept so the figures keep their final layout. The prefixes cover:
- `au*`, `bc*`, `ct*`, `gl*`, `hp*`, `wb*`, `yt*`;
- `compare-ring`, `countpop`, `dcflip`;
- `depth-bg`, `drift1`, `drift2`, `fanin`;
- `key-edge`, `key-wipe`;
- `kx-drift`, `kx-fade`, `kx-fade-up`, `kx-live`, `kx-rise`, `kx-wipe`;
- `lamp`, `mixin`, `nfscan`, `para`, `paspin`, `pmwk`, `pwbar`;
- `sbfloat`, `sbping`, `spinang`, `sy-cap`;
- `tzfade`, `tzwipe`, `vt-dust`, `vt-out`, `vxbeam`, `vxsweep`.

## Deleted

| Item | File |
|---|---|
| Custom cursor | `src/scripts/modules/cursor.js`, `initCursor` |
| Pointer glow, tilt cards, magnetic buttons, hover nav indicator | `initPointerFx` |
| Pointer depth on the hero | `initHeroDepth` |
| Scroll parallax and video-band depth | `initScroll`, `data-parallax` in `portal.py` |
| Typing effect | `initTyping` |
| Marquee and stack strip | CSS rules |
| Slide-in newsletter | `initSlide`, `newsletter_slide` |
| Book bar | `initBookBar`, `book_bar` |
| Per-word heading rise and heading highlight | `echo_headings`, `highlight_headings` |
| Odometer count-up | `animateCount` |
| Fade-up on every element | `.reveal` translate rules |
