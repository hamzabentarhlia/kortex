# Echolith shot list

Ten short loops to film or generate. Shots 1 to 4 replace a self-rendered stand-in that is already live, so the site works today and gets better as each shot arrives. Shots 5 to 10 add a full-bleed band under the hero of their page; the band is only built once the footage exists, so nothing empty ships in the meantime.

Rules for every shot:

- No faces, no readable text, no logos, no brand marks, no screens showing real client data.
- 6 to 10 seconds, seamless loop (the last frame must sit close to the first), no camera shake, no cuts.
- 16:9, 1920x1080 or larger, 24 or 30 fps. Silent: audio is stripped at encode.
- Zellige grade: deep malachite shadows (close to #0D2621), warm parchment highlights (close to #F3EEE3), and a single saffron accent (close to #F2B035) from the light source. Low saturation everywhere else.
- Slow motion only: one move per shot. The site plays these behind text, so nothing fast or busy.

How to swap one in: save the file as `media/owner/<slot>.mp4` (or `.mov`), then run `scripts/encode-media.sh media/owner/<slot>.mp4 <slot>` from the repository root, then `python3 src/build.py`. The build picks the owner clip over the rendered one and `media/manifest.json` records the source.

| # | Slot | Where it plays | Duration | Framing | Motion | Mood |
|---|---|---|---|---|---|---|
| 1 | `film-chisel` | Home hero, ambient layer behind the stone (stand-in: ambient stone loop) | 8 s | Macro, 45 degrees above the surface, shallow depth of field | A steel chisel tip taps once into dark green stone; dust lifts and settles | Quiet, deliberate |
| 2 | `film-zellige` | Home, Fès band (stand-in: ambient stone loop) | 10 s | Flat lay, top down, tiles fill the frame | A soft band of warm light sweeps left to right across green zellige | Calm, rhythmic |
| 3 | `film-parchment` | About, story band (stand-in: ambient stone loop) | 8 s | Close, low angle across the page | A reed pen draws one curved ink stroke on parchment; no letters | Patient, handmade |
| 4 | `film-lantern` | Blog index, featured cover (stand-in: article-building loop) | 6 s | Medium close, lantern off centre, dark background | Pierced brass lantern turns slowly; patterned light drifts on a green wall | Warm, still |
| 5 | `film-dusk-keys` | Every solutions page, band under the hero | 8 s | Over the shoulder from behind, hands and keyboard only, no screen | Hands type in short bursts while dusk light fades across the desk | Focused, late hours |
| 6 | `film-plaster` | How it works, band under the hero | 8 s | Macro on carved plaster (gebs), raking light from the left | Light angle shifts a few degrees so shadows lengthen in the carving | Precise, timeless |
| 7 | `film-fountain` | Audit, band under the hero | 8 s | Top down on a small courtyard fountain basin with green tiles | Water surface ripples outward from one drop | Clear, listening |
| 8 | `film-saffron` | Pricing, band under the hero | 6 s | Macro, dark slate surface | Saffron threads fall a few at a time into a small brass dish | Rich, exact |
| 9 | `film-cedar-door` | Contact, band under the hero | 8 s | Straight on, carved cedar door detail, no handles with branding | Sunlight slides across the carving from top to bottom | Welcoming, unhurried |
| 10 | `film-loom` | Resources, band under the hero | 10 s | Side view, threads in the foreground, hands soft focus without faces | A shuttle passes once; threads tighten into a green and parchment band | Methodical, building |

## Ready prompts (Veo, Runway, Kling)

Paste as written. Each prompt already carries the grade and the exclusions.

1. `film-chisel`: Macro shot at 45 degrees of a steel chisel tip tapping once into dark malachite green stone, fine stone dust lifting and slowly settling, shallow depth of field, single warm saffron key light from the upper right, deep green shadows, parchment-coloured highlights on the dust, static camera, 8 second seamless loop, cinematic, no people, no faces, no text, no logos.

2. `film-zellige`: Top-down flat lay of handmade green zellige tiles from Fès filling the frame, a soft band of warm saffron light sweeping slowly from left to right across the glaze, deep malachite shadows in the grout lines, parchment highlights on the tile edges, locked-off camera, 10 second seamless loop, no people, no text, no logos.

3. `film-parchment`: Low-angle close-up across an aged parchment sheet, a reed pen drawing one slow curved ink stroke with no letters or words, warm saffron side light, malachite green shadows at the frame edges, parchment highlights, static camera, 8 second seamless loop, no faces, no readable text, no logos.

4. `film-lantern`: Medium close-up of a pierced brass Moroccan lantern turning very slowly, patterned saffron light drifting across a dark malachite green plaster wall, parchment-toned highlights on the brass, dark background, static camera, 6 second seamless loop, no people, no text, no logos.

5. `film-dusk-keys`: Over-the-shoulder view from behind of two hands typing in short bursts on a laptop keyboard, the screen out of frame, dusk light fading across a wooden desk, deep malachite green room shadows, a small saffron desk lamp glow, slow and steady, 8 second seamless loop, no faces, no visible screen, no text, no logos.

6. `film-plaster`: Macro shot of hand-carved Moroccan plaster (gebs) under raking light from the left, the light angle shifting by a few degrees so the shadows lengthen inside the carving, parchment highlights, deep malachite shadows, a faint saffron warmth in the light, locked-off camera, 8 second seamless loop, no people, no text, no logos.

7. `film-fountain`: Top-down view of a small riad courtyard fountain basin lined with green tiles, a single water drop sending slow concentric ripples outward, saffron sunlight glinting on the ripple crests, deep malachite shadows, parchment-toned stone rim, static camera, 8 second seamless loop, no people, no text, no logos.

8. `film-saffron`: Macro shot of saffron threads falling a few at a time into a small brass dish on a dark slate surface, warm saffron key light, deep malachite green shadows, parchment highlights on the brass rim, slow motion, static camera, 6 second seamless loop, no people, no hands, no text, no logos.

9. `film-cedar-door`: Straight-on detail of a hand-carved cedar wood door in the Fès medina, a band of sunlight sliding slowly from top to bottom across the carving, deep malachite green shadows, parchment highlights, a saffron warmth in the light, static camera, 8 second seamless loop, no people, no signs, no text, no logos.

10. `film-loom`: Side view of a traditional wooden loom, threads sharp in the foreground and hands in soft focus with no faces, a shuttle passing once and the threads tightening into a band of malachite green and parchment, a thin saffron thread running through, warm side light, static camera, 10 second seamless loop, no faces, no text, no logos.
