# Motion language

Echolith moves in four verbs and no others. Each verb has a job, a duration and a property budget. Anything that does not fit one of them is deleted, or frozen at its final state.

| Verb | What it does | Where | Duration and easing | Properties |
|---|---|---|---|---|
| Carve | Clip-path reveal from one edge, top to bottom | Section headings, figures (`.vx`), step lists (`.reveal-group`), each once on first view | 560 to 600 ms, `--ease-out`, steps staggered by 60 ms | `clip-path` |
| Trace | An SVG path or line draws itself, tied to scroll or to a step | The method story link (`sy-link`), drawn diagrams (`.draw`), the section rail, the scroll progress thread, the home signature shards | Scroll-linked, or one pass on view | `clip-path`, `transform: scale` |
| Echo | One delayed ghost of the text at 12% opacity, offset 3 to 8 px | Hero headline (`h1 .hw`) and the echo test only | 1.6 s, once, after the headline lands | `opacity`, `transform` |
| Settle | A short spring on press and selection | Buttons, tier and calculator selection, segmented controls, theme switch | 120 to 220 ms, `cubic-bezier(.3,1.4,.5,1)` | `transform`, `opacity` |

## Rules

- **Properties.** Animate `transform`, `opacity` and `clip-path` only. `scripts/` and CSS were filtered so that no transition names another property.
- **Reduced motion.** `prefers-reduced-motion: reduce` turns every animation and transition off. Reveals render in place, the thread and the home sequence fall back to the static list.
- **Save-Data.** With Save-Data on, no reveals are attached. The hero shader stays off and the poster is used.
- **Hidden tab.** When the tab is hidden, `html.tab-hidden` pauses CSS animations. Scroll work stops, and the Fès clock skips its updates.
- **No ambient loops.** There are no floats, bobs, pulses, sheens, spins or drifts. The diagram keyframes that did this now run for 1 ms with `both` fill, so each figure shows its final, readable state.
- **Removed:**
  - custom cursor and pointer glow;
  - tilt-and-glow cards;
  - magnetic buttons;
  - pointer parallax on the hero;
  - scroll parallax on screenshots and video bands;
  - typing effect;
  - marquee;
  - slide-in newsletter;
  - per-word rise on every heading;
  - highlight under every heading;
  - odometer count-up;
  - fade-up on every element.

## Signature moments

| Page | Moment | Verb |
|---|---|---|
| Home | Pinned, scroll-scrubbed "one video in, 28 assets out". About 190vh. Four slots land from the frame. The static list is the fallback. | Trace and Settle |
| Method | Pipeline line traced step by step next to the recorded UI video | Trace |
| Pricing | Recommended tier settles on selection, with the zellige tile behind it | Settle |
| Proof | Run rows appear from the run file only. Honest empty state until Run 1. | Carve |
| Echo test | Your sentence is echoed once | Echo |
| Articles | Rail and reading thread trace the current section | Trace |
| Contact | Fields settle on focus | Settle |

## Ambient life

These are real values, not decoration:
- Fès local time in the footer (`Africa/Casablanca`, updated every 30 s while visible).
- Studio slots from `data/studio.json`, shown only when `updated` is within 45 days. It is empty until the owner fills it.
- The scroll progress thread.
