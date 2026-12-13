# Echolith shot list

Twelve abstract loops to film or generate. Each one has a slot on the site. Slots with a stand-in play a self-rendered loop until the footage arrives; the others add a band under the hero of their page, and the band is built only once the file exists, so nothing empty ships.

Rules for every shot:

- No faces, no readable text, no logos, no brand marks, no screens.
- One slow move per shot, no camera shake, no cuts. The site plays these behind text.
- 16:9, 1920x1080 or larger, 24 or 30 fps. Silent: audio is stripped at encode.
- Zellige grade: malachite shadows (close to #0D2621), parchment highlights (close to #F3EEE3), one saffron accent (close to #F2B035) from the light source. `scripts/ingest-media.mjs` applies the grade, so deliver the clip ungraded or lightly graded.
- Loop point: film or generate at least 0.6 s longer than the duration. The ingest cuts at the loop point and crossfades the last 0.6 s into the first frame, so the join is invisible.

How to add a shot: drop the file into `media/incoming/` named after its slot (for example `media/incoming/film-dust.mp4`), run `node scripts/ingest-media.mjs`, then `python3 src/build.py`. The script trims, loops, grades, encodes AV1 and H.264 at 1080p and 720p, writes AVIF, WebP and JPEG posters, records the file in `media/manifest.json` and checks the media budget (under 45 MB in total, no file over 8 MB).

Loop shots (`loop-*`) start from one of the brand stills in `media/incoming/images/` (the `still` named in the table). Generate image-to-video from that still at 16:9, then drop the clip into `media/incoming/` as `loop-hero.mp4` and so on. After the build, the clip plays over the still in every slot that still fills, cropped to the slot by its focal point in `media/images/focal.json`. The still stays visible as the poster until the clip plays, and stays in place for reduced motion and Save-Data.

The founder explainer uses the same folder: `founder-explainer-en.mp4`, `founder-explainer-fr.mp4`, captions as `founder-explainer-en.vtt` and `founder-explainer-fr.vtt`, chapters as `founder-explainer-en-chapters.vtt` and `founder-explainer-fr-chapters.vtt`. The about page swaps its "in preparation" state for the player, chapter list and transcript once a video and its captions exist.

| # | Slot | Where it plays | Duration | Loop point | Framing | Motion | Mood |
|---|---|---|---|---|---|---|---|
| 1 | `film-chisel` | Home hero, ambient layer behind the stone | 8 s | cut at 8.0 s, 0.6 s crossfade into 0.0 s | Macro, 45 degrees above the surface, shallow depth of field | A steel chisel tip taps once into dark green stone; dust lifts and settles | Quiet, deliberate |
| 2 | `film-zellige` | Home, Fès band | 10 s | cut at 10.0 s, 0.6 s crossfade into 0.0 s | Flat lay, top down, tiles fill the frame | A soft band of warm light sweeps left to right across green zellige | Calm, rhythmic |
| 3 | `film-parchment` | About, story band | 8 s | cut at 8.0 s, 0.6 s crossfade into 0.0 s | Close, low angle across the page | A reed pen draws one curved ink stroke on parchment; no letters | Patient, handmade |
| 4 | `film-lantern` | Blog index, featured cover | 6 s | cut at 6.0 s, 0.6 s crossfade into 0.0 s | Medium close, lantern off centre, dark background | Pierced brass lantern turns slowly; patterned light drifts on a green wall | Warm, still |
| 5 | `film-dusk-keys` | Every solutions page, band under the hero | 8 s | cut at 8.0 s, 0.6 s crossfade into 0.0 s | Over the shoulder from behind, hands and keyboard only, no screen | Hands type in short bursts while dusk light fades across the desk | Focused, late hours |
| 6 | `film-plaster` | Method, band under the hero | 8 s | cut at 8.0 s, 0.6 s crossfade into 0.0 s | Macro on carved plaster (gebs), raking light from the left | Light angle shifts a few degrees so shadows lengthen in the carving | Precise, timeless |
| 7 | `film-fountain` | Audit, band under the hero | 8 s | cut at 8.0 s, 0.6 s crossfade into 0.0 s | Top down on a small courtyard fountain basin with green tiles | Water surface ripples outward from one drop | Clear, listening |
| 8 | `film-saffron` | Pricing, band under the hero | 6 s | cut at 6.0 s, 0.6 s crossfade into 0.0 s | Macro, dark slate surface | Saffron threads fall a few at a time into a small brass dish | Rich, exact |
| 9 | `film-cedar-door` | Contact, band under the hero | 8 s | cut at 8.0 s, 0.6 s crossfade into 0.0 s | Straight on, carved cedar door detail, no handles with branding | Sunlight slides across the carving from top to bottom | Welcoming, unhurried |
| 10 | `film-loom` | Resources, band under the hero | 10 s | cut at 10.0 s, 0.6 s crossfade into 0.0 s | Side view, threads in the foreground, hands soft focus without faces | A shuttle passes once; threads tighten into a green and parchment band | Methodical, building |
| 11 | `film-dust` | Proof, band under the hero | 8 s | cut at 8.0 s, 0.6 s crossfade into 0.0 s | Wide, a dark interior, one shaft of light from a high window crossing the frame diagonally | Fine dust drifts slowly through the shaft and catches the light | Still, exact |
| 12 | `film-relief` | Case studies, band under the hero | 8 s | cut at 8.0 s, 0.6 s crossfade into 0.0 s | Macro at a low angle, the chisel held at 30 degrees to the stone, hand out of frame | The chisel edge shaves one thin curl from a geometric relief; chips fall out of frame | Careful, earned |
| 13 | `loop-hero` (still: `pavilion-pool`) | Home hero in dark mode, over the pavilion still | 7 s | cut at 6.4 s, 0.6 s crossfade into 0.0 s | The pavilion still at 21:9, unchanged | Slow 3% push toward the pavilion; a faint breeze shivers the pool surface | Still, early light |
| 14 | `loop-ripple` (still: `ripple-pool`) | /echo-test/ hero, over the ripple pool still | 7 s | cut at 6.4 s, 0.6 s crossfade into 0.0 s | The ripple pool still at 4:5, unchanged | Rings spread from the centre and fade at the tile edge; 2% push | Calm, measured |
| 15 | `loop-sand` (still: `sand-pour`) | Article covers, over the sand pour still | 7 s | cut at 6.4 s, 0.6 s crossfade into 0.0 s | The sand pour still at 3:2, unchanged | Thin steady stream of sand; grains settle on the cone; 3% push | Patient |
| 16 | `loop-spiral` (still: `spiral-dome`) | Home signature frame and phone hero, over the spiral stair still | 8 s | cut at 7.4 s, 0.6 s crossfade into 0.0 s | Looking straight up the spiral stair, as in the still | Slow 4 degree turn around the vertical axis; light in the oculus steady | Hypnotic, slow |

## Text-to-video prompts (Veo, Runway, Kling)

Paste as written. Each prompt carries the grade, the duration and the exclusions.

1. `film-chisel` (8 s, loop at 8.0 s): Macro shot at 45 degrees of a steel chisel tip tapping once into dark malachite green stone, fine stone dust lifting and slowly settling, shallow depth of field, single warm saffron key light from the upper right, deep green shadows, parchment-coloured highlights on the dust, static camera, 8 second loop with no visible join, cinematic, no people, no faces, no text, no logos.

2. `film-zellige` (10 s, loop at 10.0 s): Top-down flat lay of handmade green zellige tiles from Fès filling the frame, a soft band of warm saffron light sweeping slowly from left to right across the glaze, deep malachite shadows in the grout lines, parchment highlights on the tile edges, locked-off camera, 10 second loop with no visible join, no people, no text, no logos.

3. `film-parchment` (8 s, loop at 8.0 s): Low-angle close-up across an aged parchment sheet, a reed pen drawing one slow curved ink stroke with no letters or words, warm saffron side light, malachite green shadows at the frame edges, parchment highlights, static camera, 8 second loop with no visible join, no faces, no readable text, no logos.

4. `film-lantern` (6 s, loop at 6.0 s): Medium close-up of a pierced brass Moroccan lantern turning very slowly, patterned saffron light drifting across a dark malachite green plaster wall, parchment-toned highlights on the brass, dark background, static camera, 6 second loop with no visible join, no people, no text, no logos.

5. `film-dusk-keys` (8 s, loop at 8.0 s): Over-the-shoulder view from behind of two hands typing in short bursts on a laptop keyboard, the screen out of frame, dusk light fading across a wooden desk, deep malachite green room shadows, a small saffron desk lamp glow, slow and steady, 8 second loop with no visible join, no faces, no visible screen, no text, no logos.

6. `film-plaster` (8 s, loop at 8.0 s): Macro shot of hand-carved Moroccan plaster (gebs) under raking light from the left, the light angle shifting by a few degrees so the shadows lengthen inside the carving, parchment highlights, deep malachite shadows, a faint saffron warmth in the light, locked-off camera, 8 second loop with no visible join, no people, no text, no logos.

7. `film-fountain` (8 s, loop at 8.0 s): Top-down view of a small riad courtyard fountain basin lined with green tiles, a single water drop sending slow concentric ripples outward, saffron sunlight glinting on the ripple crests, deep malachite shadows, parchment-toned stone rim, static camera, 8 second loop with no visible join, no people, no text, no logos.

8. `film-saffron` (6 s, loop at 6.0 s): Macro shot of saffron threads falling a few at a time into a small brass dish on a dark slate surface, warm saffron key light, deep malachite green shadows, parchment highlights on the brass rim, slow motion, static camera, 6 second loop with no visible join, no people, no hands, no text, no logos.

9. `film-cedar-door` (8 s, loop at 8.0 s): Straight-on detail of a hand-carved cedar wood door in the Fès medina, a band of sunlight sliding slowly from top to bottom across the carving, deep malachite green shadows, parchment highlights, a saffron warmth in the light, static camera, 8 second loop with no visible join, no people, no signs, no text, no logos.

10. `film-loom` (10 s, loop at 10.0 s): Side view of a traditional wooden loom, threads sharp in the foreground and hands in soft focus with no faces, a shuttle passing once and the threads tightening into a band of malachite green and parchment, a thin saffron thread running through, warm side light, static camera, 10 second loop with no visible join, no faces, no text, no logos.

11. `film-dust` (8 s, loop at 8.0 s): Wide shot of a dark plastered interior in a Fès riad, a single shaft of warm saffron light falling diagonally from a high window, fine dust drifting slowly through the beam, deep malachite green shadows on the walls, parchment-toned highlights where the light lands on the floor, locked-off camera, 8 second loop with no visible join, no people, no text, no logos.

12. `film-relief` (8 s, loop at 8.0 s): Macro shot at a low angle of a flat steel chisel held at 30 degrees against pale stone, shaving one thin curl from a carved geometric star relief, small chips falling out of frame, raking saffron light from the left, deep malachite green shadows in the carving, parchment highlights on the stone, hand out of frame, locked-off camera, 8 second loop with no visible join, no faces, no text, no logos.

13. `loop-hero` (7 s, loop at 6.4 s): Slow 3 percent push-in toward the travertine pavilion over the full clip, a faint breeze shivers the surface of the green-tiled pool, dawn light holds steady, 7 second clip. Image-to-video from the supplied still, same framing and grade, locked exposure, loops with no visible join, no new objects, no people, no faces, no text, no logos.

14. `loop-ripple` (7 s, loop at 6.4 s): Concentric ripples spread slowly from the centre of the zellige pool and fade before the tile edge, camera static with a 2 percent push-in, light unchanged, 7 second clip. Image-to-video from the supplied still, same framing and grade, locked exposure, loops with no visible join, no new objects, no people, no faces, no text, no logos.

15. `loop-sand` (7 s, loop at 6.4 s): A thin steady stream of pale sand keeps pouring, grains settle and slide on the cone below, camera static with a 3 percent push-in, light unchanged, 7 second clip. Image-to-video from the supplied still, same framing and grade, locked exposure, loops with no visible join, no new objects, no people, no faces, no text, no logos.

16. `loop-spiral` (8 s, loop at 7.4 s): Looking straight up a spiral stone stair toward a glass oculus, the view turns slowly by 4 degrees around the vertical axis over the full clip, light in the oculus steady, 8 second clip. Image-to-video from the supplied still, same framing and grade, locked exposure, loops with no visible join, no new objects, no people, no faces, no text, no logos.
