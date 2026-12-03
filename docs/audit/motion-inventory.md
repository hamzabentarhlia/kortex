# Motion inventory

Every effect that ships. Not in this inventory means not shipped. Easing `out` is `cubic-bezier(.22,1,.36,1)`, `ease` is `cubic-bezier(.2,.7,.2,1)`. Every animated property is transform, opacity, clip-path or filter; the only other changes are the paint-only state changes listed at the end.

Under `prefers-reduced-motion: reduce` or Save-Data, every row marked "removed" renders its final state at once: no autoplay video, no shader, no parallax, no scroll choreography. `scripts/test-alive.mjs` asserts that no transform, translate, scale, rotate or clip-path animation runs while scrolling under reduced motion, and `scripts/test-video.mjs` asserts posters only, no video bytes and no WebGL canvas under both reduced motion and Save-Data. Without JavaScript every page is complete and readable: all reveal states are scoped to `.js`.

Motion layers that are not part of the first paint (cursor ring, card glow, magnetic buttons, the stone shader, the hero video) start after the load event and an idle callback, so they never compete with the largest contentful paint. There is no preloader.

## Navigation

| Page | Element | Trigger | Properties | Duration, easing | Reduced motion |
|---|---|---|---|---|---|
| Every page | Page wipe | Cross-document View Transition | Old page opacity to 0; new page clip-path rises with a jagged stone edge over a parchment (light) or malachite (dark) ground | 300 ms, out | `@view-transition` none |
| Every page | Wordmark morph | Same | The header wordmark keeps its own transition name: old copy fades, blurs 3 px and narrows (scaleX .94), new copy arrives from scaleX 1.06 and blur 3 px | 300 ms, in-out then out | No animation |
| Long pages, 1440 px and wider | Section rail | Same | Excluded from the snapshot (own transition name, old copy hidden, no group animation), so it never flies across the screen | none | Same |

## Entry

| Page | Element | Trigger | Properties | Duration, easing | Reduced motion |
|---|---|---|---|---|---|
| Every page with a display headline | Mono eyebrow | Load, first page of the session | opacity | 500 ms, out | Removed |
| Same | Headline words (split at build time) | Load, first page of the session | opacity, transform (rise 24 px), plus an echo ghost per word (`::after`, opacity 0 to .08 to 0, translate 6 px) | 620 ms each, 60 ms stagger, first 10 words; ghost 1,600 ms | Removed |
| Same, one per page | Key phrase in the headline | Load, after the last word | Set in italic saffron at build time; clip-path inset wipe left to right with a 12 px soft saffron edge (`::before`, transform) | 900 ms, out, starts at 900 ms | Static italic phrase |
| Same | Lead paragraph, buttons, note | Load | opacity, transform (14 px) | 600 ms, delay 560 to 700 ms, out | Removed |
| Every page | Header | Load | opacity, transform (14 px) | 700 ms, delay 300 ms, out | Removed |
| Every page after the first | None of the above | Navigation | `html.no-entry` skips the sequence | - | - |

## Scroll

| Page | Element | Trigger | Properties | Duration, easing | Reduced motion |
|---|---|---|---|---|---|
| Every page with section heads | Section heading words | Section head enters the viewport | Each word rises (transform .4 em, opacity) with its own echo ghost (`::after`, opacity, translate 6 px) | 500 to 700 ms, out, 45 ms per word | Removed, ghost not rendered |
| Same | Highlighter on the last word | Enters the viewport, once | clip-path inset sweep behind the word | 500 ms, out, 240 ms delay | Static highlight |
| All | Section heads, tables, FAQs, answer blocks | Enters the viewport | opacity, transform (rise 16 px) | 380 ms, ease, once | Removed |
| All | Visual blocks (`.vx`) | Enters the viewport | opacity, transform (40 px), 80 ms after the text | 380 ms, ease, once | Removed |
| All | Chart and diagram connectors (`.fx-l`) | Visual block enters the viewport | clip-path inset draws each line left to right | 1,000 ms, out, 70 ms stagger | Drawn at once |
| Home | Audience icons | Card group enters the viewport | clip-path inset draws each icon left to right | 800 ms, out, 60 ms stagger | Drawn at once |
| Proof | Step number rings | Group enters the viewport | ring turns into place (transform rotate, scale .6 to 1) and fades in | 900 ms, out, 120 ms stagger | Static ring |
| All | Scroll depth, ornaments | Scroll position (CSS `view()` timeline; one rAF fallback elsewhere) | The large section number behind each heading moves at 1.1x (translateY, max 40 px) | linear, scroll-linked | Removed |
| Home, about, every page with a band | Scroll depth, band backgrounds | Same | The band video or still moves at 0.85x (translateY, max 40 px) inside a 40 px bleed, so no edge shows | linear, scroll-linked | Removed |
| Home, about, every page with a band | Band reveal | Band top passes three quarters of the viewport height | clip-path inset opens the band from its top edge down (from a 1 px line, so the observer can see it) to 0; the band's video only starts once the reveal has finished | 700 ms, out | Band shown at once, poster only |
| Every page with an inverted band | Inverted band | Scroll position (CSS `view()`) | clip-path inset wipe from the bottom | linear, entry 0 to 60 percent | Removed |
| All | Section rule | Scroll position (CSS `view()`) | transform scaleX, left to right (right to left in RTL) | linear | Removed |
| All with section numbers | Mono section index | Enters the viewport | text ticks from 00 to the number | about 400 ms, once | Final number |
| Home | Fact counters | Enters the viewport | Odometer: each digit column rolls (transform translateY) | 900 ms, out, 90 ms per digit | Final number at once |
| Home | Fact captions | After the last digit lands | opacity, transform (8 px) | 500 ms, out | Visible |
| All with card groups | Card stagger | Enters the viewport | opacity, transform (10 px) | 380 ms, 60 ms stagger | Removed |
| Articles, teardowns | Reading progress bar | Scroll | transform scaleX | scroll-linked | Removed |
| Articles, teardowns | Contents indicator | Active heading changes | transform translateY | 360 ms, out | Instant |
| Long pages, 1440 px and wider | Section rail | Active section changes (one IntersectionObserver over every section, the hero and a footer sentinel) | Active dot scale 1.667 (transform) and saffron fill; label opacity; whole rail fades in after the hero and out at the footer | 200 ms | Instant |
| How it works | Scroll story, one pinned stage | Scroll through a 460vh track (CSS sticky, native scroll speed) | One progress variable drives paused CSS animations: the stone crack draws (clip-path), fragments fly to the brief and the asset tiles (transform, opacity), tiles light, review checks and citation lines draw (clip-path), caption and counter cross-fade, progress bar scales | Tied to scroll | Static finished diagram with all five steps; also below 640 px and without JS |
| Blog posts | Newer and older tiles | Enters the viewport | clip-path cover reveal | 700 ms, out | Removed |
| Footer | Wordmark | Enters the viewport | opacity, transform (10 px) | 380 ms, ease, once | Removed |

## Video

Every slot, its file, size, codec, poster and source is in `media/manifest.json` and in the report. All loops are muted, `playsinline`, AV1 with an H.264 fallback at 720p and 1080p, with AVIF, WebP and JPEG posters. A light-theme render exists wherever the clip shows interface colour, and the player swaps it when the theme changes.

| Page | Slot | Trigger | Behaviour | Reduced motion and Save-Data |
|---|---|---|---|---|
| Every page | Autoplay rule | Any loop in the viewport, re-elected on scroll (page and horizontal rows) | One player registry elects the most visible loop, ties going to the one nearest the viewport centre; every other loop pauses, so there is never more than one autoplaying video in the viewport. A loop the visitor starts with its button wins while it stays visible | No autoplay at all |
| Home | Hero ambient layer (`film-chisel`, stand-in: ambient stone loop) | After load and 600 ms | Fades to 38 percent behind the stone; never plays while the WebGL stone is running | Not loaded |
| Home | Fès band (`film-zellige`, stand-in: ambient stone loop) | Band revealed | Loop behind the copy, depth 0.85x | Poster |
| Home | Asset cards (stand-ins: asset-building loops) | Card in view and elected | 6 s loops | Poster, play button removed |
| Home | Cards dealt (`deal-en`, `deal-fr`) | In view and elected | Six deliverable cards dealt from one deck | Poster |
| Home, how it works | Pipeline (`pipeline-en`, `pipeline-fr`) | Scroll position across its section | Scrubbed: no autoplay, no loop; `currentTime` follows scroll progress, each seek waits for `requestVideoFrameCallback` (or `seeked`) before the next; scrolling up rewinds | Poster only |
| Pricing | Dashboard walkthrough, labelled Example | In view and elected | Loop | Poster |
| Audit | Sample report scroll (`report-en`, `report-fr`) | In view and elected | Loop; the sample is captioned as illustrative and invented | Poster |
| /stone/ | Echo test (`echo-en`, `echo-fr`) | In view and elected | Loop of the stone page's own test | Poster |
| Glossary | Cards flipping (`glossary-en`, `glossary-fr`) | In view and elected | Loop | Poster |
| About | Story band (`film-parchment`, stand-in: ambient stone loop) | Band revealed | Loop, depth 0.85x | Poster |
| Every solutions page | Pipeline loop under the hero | In view and elected | Loop | Poster |
| Blog index | Featured cover (`film-lantern`, stand-in: article-building loop) | In view and elected | Loop inside the cover; image scale on hover | Poster |
| Solutions, how it works, audit, pricing, contact, resources | Owner bands (`film-dusk-keys`, `film-plaster`, `film-fountain`, `film-saffron`, `film-cedar-door`, `film-loom`) | Band revealed | Built only once the owner's footage exists in `media/owner/`; until then nothing renders | - |

## Rest

| Page | Element | Trigger | Properties | Duration, easing | Reduced motion |
|---|---|---|---|---|---|
| Home | Echo stone (WebGL) | After load and idle, then pointer movement; slow autonomous path on touch | Canvas fades in over the still (opacity); ripples rendered in the shader with a saffron rim on malachite stone; light follows the pointer | Fade 1,400 ms; each ripple 4.5 s; 30 fps cap on coarse pointers, DPR capped at 1.5; paused off screen and on hidden tabs | Not started; the AVIF, WebP or JPEG still stays. Same under Save-Data, without WebGL and without JS |
| 404 | Field canvas | Always, pointer gravity within 170 px on a fine pointer | canvas pixels, requestAnimationFrame | continuous, stops off screen and on hidden tabs | One frozen frame |
| Every page | Lamp glow | Page scroll (`animation-timeline: scroll(root)`) | transform of a soft saffron radial glow | scroll-linked | Static |
| Every page | Grain | Static | Fixed noise overlay | - | Same |
| Home (one per page) | Stack strip marquee | Always; direction follows the last scroll direction; pauses on hover | transform translateX | continuous | Static row of chips |
| Hero and portal visuals | Live status dots | Always | transform, opacity | 2.4 s, ease-in-out | Removed |
| All | Every animation | Tab hidden | `animation-play-state: paused`; videos pause | - | - |

## Interaction

| Page | Element | Trigger | Properties | Duration, easing | Reduced motion |
|---|---|---|---|---|---|
| All | Buttons (primary, ghost, outline) | Pointer move, enter, leave, press | Magnetic pull (transform translate, capped at 8 px), scale .98 on press; a saffron fill sweeps in from the entry point and out toward the exit point (clip-path circle) | per pointer event; sweep 450 ms, out | Removed; colour change only |
| All | Card tilt | Pointer move | transform rotate, at most 4 degrees | per pointer event | Removed |
| All | Card glow | Pointer over a card | soft saffron radial glow follows the cursor (transform, opacity) | 300 ms fade | Removed |
| All | Card images and covers | Hover | transform scale 1.04 inside a clipped frame | 600 ms, out | Removed |
| All | Card hover | Hover | transform translateY(-3 px), background step | 360 ms, out | Removed |
| Every page, fine pointer | Cursor ring | Pointer movement | Ring follows with a 0.2 lerp (transform); scales over links and buttons; fills and shows one verb over draggable rows (Drag), media (Play, Pause), cards (Open) and article, teardown and glossary links (Read; FR: Glisser, Lecture, Pause, Ouvrir, Lire); hidden over text fields and scrubbed video; the native cursor stays | 350 ms, out | Not created; also not created on touch |
| All | Text links | Hover, focus | underline draws (background-size) | 360 ms, out | Instant |
| All | Accordions | Click | details content height, plus sign rotates 45 degrees | 360 ms, out | Instant |
| Home | Deliverable row | Drag, arrow keys, touch scroll | scrollLeft with inertia (decays 6 percent per frame), scroll-snap; cards lift on grab (translate -6 px) | lift 360 ms | No inertia, no lift |
| Home | Deliverable fan | Row enters the viewport | Six cards start as one stack (translate, rotate) and fan out | 1,000 ms, out, 80 ms per card | In place |
| Home | Pipeline demo run | In view at 55 percent once, or the Run button | Stage nodes light in sequence; connecting line draws (clip-path inset, both orientations, RTL aware); eight cards deal | 600 ms per stage | Final state at once |
| Home, how it works | Demo and stage log lines | Each stage | Text types in, height reserved | 16 to 18 ms per two characters | Final text |
| Contact | Floating labels | Focus, input | transform, scale .78 | 180 ms, out | Instant |
| All | Theme toggle | Click | icon opacity, rotate and scale; page colours cross-fade with a View Transition | 240 ms | Instant |
| Pricing | Compare toggle, calculator figures | Click, input | row opacity; text count-up | 300 to 360 ms | Instant |
| Glossary | Flip cards | Click, Enter | transform rotateY | 700 ms, out | Instant |
| Compare pages | Verdict slider | Input | opacity, transform scale .985 on the other column | 360 ms | Instant |
| Solutions | Source toggle | Change | opacity, transform (8 px) | 360 ms, out | Removed |
| Checklist | Score bar | Tick | transform scaleX | 360 ms, out | Instant |
| Comparison tables | Winning-cell check | Table enters the viewport | clip-path draws the check | 500 ms, out | Static check |
| Every page | Sound | - | None. No audio plays at any point | - | - |

## Not on transform, opacity, clip-path or filter

Paint-only state changes with no layout effect: border, background and text colour on hover and on the active rail dot (180 to 300 ms), the canvas and the shader (pixels), video frames, and the text changes for counters, index ticks, typed log lines and calculator figures.
