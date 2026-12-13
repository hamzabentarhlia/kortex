import math

ICONS = {}

icon_path = lambda name: ICONS.get(name, "")

EXAMPLE = {"en": "Example", "fr": "Exemple", "ar": "مثال"}
DEMO = {"en": "Demo data", "fr": "Données de démo", "ar": "بيانات تجريبية"}
ILLUSTRATIVE = {"en": "Illustrative", "fr": "Illustratif", "ar": "توضيحي"}
SAMPLE = {"en": "Sample", "fr": "Exemple", "ar": "نموذج"}
BRAND = "acme.com"
import json as _json
from pathlib import Path as _Path
ENGINES = _json.loads((_Path(__file__).resolve().parent.parent.parent / "data" / "engines.json").read_text(encoding="utf-8"))["engines"]

_state = {"prefix": "v", "n": 0}


def reset(prefix):
    _state["prefix"] = prefix
    _state["n"] = 0


def uid():
    _state["n"] += 1
    return f'{_state["prefix"]}-{_state["n"]}'


def T(lang, en, fr, ar):
    return {"en": en, "fr": fr, "ar": ar}[lang]


def icon(name, cls=""):
    path = icon_path(name)
    if not path:
        return ""
    c = f' class="{cls}"' if cls else ""
    return f'<svg viewBox="0 0 24 24"{c} fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="square" stroke-linejoin="miter" aria-hidden="true" focusable="false">{path}</svg>'


def label(text, kind="example"):
    return f'<span class="vx-label vx-label-{kind}">{text}</span>'


def node(ic, title, sub="", cls=""):
    s = f"<small>{sub}</small>" if sub else ""
    return f'<div class="vx-node {cls}"><span class="vx-node-ring">{icon(ic)}</span><span class="vx-node-t"><b>{title}</b>{s}</span></div>'


def beam(cls=""):
    return f'<span class="vx-beam {cls}" aria-hidden="true"><i></i></span>'


def tile(ic, title, sub="", cls="", i=0, lines=2):
    s = f"<small>{sub}</small>" if sub else ""
    sk = "".join(f'<i style="--w:{w}%"></i>' for w in [88, 64, 76][:lines])
    return f'<div class="vx-tile {cls}" style="--i:{i}"><span class="vx-tile-ic">{icon(ic)}</span><span class="vx-tile-t"><b>{title}</b>{s}</span><span class="vx-sk">{sk}</span></div>'


def cite(text=BRAND, cls=""):
    return f'<span class="vx-cite {cls}">{icon("link")}<span dir="ltr">{text}</span></span>'


def chip(name, cls=""):
    return f'<span class="vx-chip {cls}" dir="ltr">{name}</span>'


def stamp(text, cls=""):
    return f'<span class="vx-stamp {cls}"><span>{icon("check")}{text}</span></span>'


def answer(question, lines, sources, engine="", tag="", cls="", typed=False):
    head = f'<div class="vx-ans-h">{chip(engine) if engine else ""}{tag}</div>'
    q = f'<p class="vx-ans-q">{icon("search")}<span>{question}</span></p>' if question else ""
    body = ""
    for ln in lines:
        if isinstance(ln, (int, float)):
            body += f'<i class="vx-line" style="--w:{ln}%"></i>'
        else:
            body += f'<p class="vx-ans-p">{ln}</p>'
    srcs = "".join(cite(s, "is-hl") if hl else f'<span class="vx-src" dir="ltr">{s}</span>' for s, hl in sources)
    typer = " data-typer" if typed else ""
    return f'<div class="vx-answer {cls}"{typer}>{head}{q}<div class="vx-ans-b">{body}</div><div class="vx-ans-s">{srcs}</div></div>'


def wipe_mask(mid, cls="vx-wipe"):
    return f'<mask id="{mid}" maskUnits="userSpaceOnUse"><rect class="{cls}" x="-5%" y="-5%" width="110%" height="110%" fill="#fff"/></mask>'


def gauge(value, maximum, caption="", size=160, cls="", unit=""):
    r = size * 0.4
    cx = cy = size / 2
    frac = max(0.0, min(1.0, value / maximum)) if maximum else 0
    a0, a1 = math.pi * 0.75, math.pi * 2.25
    def pt(a):
        return cx + r * math.cos(a), cy + r * math.sin(a)
    x0, y0 = pt(a0)
    x1, y1 = pt(a1)
    track = f"M{x0:.1f} {y0:.1f} A{r:.1f} {r:.1f} 0 1 1 {x1:.1f} {y1:.1f}"
    ticks = "".join(
        f'<line x1="{cx + (r - 9) * math.cos(a0 + (a1 - a0) * k / 10):.1f}" y1="{cy + (r - 9) * math.sin(a0 + (a1 - a0) * k / 10):.1f}" x2="{cx + (r - 4) * math.cos(a0 + (a1 - a0) * k / 10):.1f}" y2="{cy + (r - 4) * math.sin(a0 + (a1 - a0) * k / 10):.1f}" class="vg-tick"/>'
        for k in range(11)
    )
    deg = -135 + 270 * frac
    shown = f"{value:g}{unit}"
    return (
        f'<div class="vx-gauge {cls}" style="--deg:{deg:.1f}deg"><svg viewBox="0 0 {size} {size}" aria-hidden="true" focusable="false">'
        f'<path d="{track}" class="vg-track"/>{ticks}'
        f'<g class="vg-needle" style="transform-origin:{cx}px {cy}px"><path d="M{cx} {cy - r + 14} L{cx - 4} {cy} L{cx + 4} {cy}z"/></g><circle cx="{cx}" cy="{cy}" r="7" class="vg-hub"/></svg>'
        f'<span class="vg-val">{shown}</span>{f"<span class=vg-cap>{caption}</span>" if caption else ""}</div>'
    )


def bars(rows, maximum=None, cls="", unit=""):
    m = maximum or max(v for _, v, *_ in rows) or 1
    out = []
    for i, row in enumerate(rows):
        name, v = row[0], row[1]
        hl = len(row) > 2 and row[2]
        txt = row[3] if len(row) > 3 else f"{v:g}{unit}"
        out.append(
            f'<div class="vb-row{" is-hl" if hl else ""}" style="--i:{i}"><span class="vb-k">{name}</span>'
            f'<span class="vb-track"><i style="--s:{v / m:.3f}"></i></span><span class="vb-v">{txt}</span></div>'
        )
    return f'<div class="vx-bars {cls}">{"".join(out)}</div>'


def donut(parts, size=140, cls="", center=""):
    total = sum(v for _, v, _ in parts) or 1
    r, c = size * 0.36, size / 2
    circ = 2 * math.pi * r
    acc = 0.0
    segs = []
    for name, v, tone in parts:
        frac = v / total
        segs.append(
            f'<circle cx="{c}" cy="{c}" r="{r:.1f}" class="vd-seg vd-{tone}" stroke-dasharray="{max(frac * circ - 2, 0.5):.1f} {circ:.1f}" '
            f'transform="rotate({-90 + acc * 360:.1f} {c} {c})"/>'
        )
        acc += frac
    legend = "".join(f'<li><i class="vd-{tone}"></i>{name}<b>{v:g}</b></li>' for name, v, tone in parts)
    mid = f'<span class="vd-mid">{center}</span>' if center else ""
    return (
        f'<div class="vx-donut {cls}"><div class="vd-ring"><svg viewBox="0 0 {size} {size}" aria-hidden="true" focusable="false">'
        f'<circle cx="{c}" cy="{c}" r="{r:.1f}" class="vd-track"/>{"".join(segs)}</svg>{mid}</div><ul class="vd-legend">{legend}</ul></div>'
    )


def spark(values, w=120, h=36, cls=""):
    m, n = max(values) or 1, len(values)
    pts = " ".join(f"{i * w / (n - 1):.1f},{h - 3 - v / m * (h - 8):.1f}" for i, v in enumerate(values))
    mid = uid()
    return (
        f'<svg class="vx-spark {cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true" focusable="false"><defs>{wipe_mask(mid)}</defs>'
        f'<polyline points="{pts}" mask="url(#{mid})"/></svg>'
    )


def frame(inner, kind="browser", url="", cls=""):
    if kind == "phone":
        return f'<div class="vx-phone {cls}"><span class="vx-phone-notch"></span><div class="vx-phone-screen">{inner}</div></div>'
    return (
        f'<div class="vx-browser {cls}"><div class="vx-browser-bar"><span class="vx-dots"><i></i><i></i><i></i></span>'
        f'<span class="vx-url" dir="ltr">{icon("lock")}{url}</span></div><div class="vx-browser-body">{inner}</div></div>'
    )
