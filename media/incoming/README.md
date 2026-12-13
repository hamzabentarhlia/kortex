# Incoming media

Drop footage here, named after its slot, then run `node scripts/ingest-media.mjs` and `python3 src/build.py`.

- Abstract loops: `film-<slot>.mp4` (or `.mov`, `.webm`). Slots, durations and loop points are in `data/shots.json` and `docs/media/SHOT-LIST.md`.
- Founder explainer: `founder-explainer-en.mp4`, `founder-explainer-fr.mp4`, captions `founder-explainer-<lang>.vtt`, chapters `founder-explainer-<lang>-chapters.vtt`.

Processed originals move to `media/incoming/.done/`, which git ignores.
