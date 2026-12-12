import html
import json
from pathlib import Path

DATA = json.loads((Path(__file__).resolve().parent.parent.parent / "data" / "figures.json").read_text(encoding="utf-8"))
TAG = {"en": {"example": "Example", "illustrative": "Illustrative", "real": "Data"}, "fr": {"example": "Exemple", "illustrative": "Illustratif", "real": "Données"}}
NODATA = {"en": '<span class="sr-only">No data</span>', "fr": '<span class="sr-only">Pas de donnée</span>'}


def esc(s):
    return html.escape(str(s), quote=True)


def tx(v, lang):
    if isinstance(v, dict):
        return v.get(lang, v.get("en", ""))
    return v


def acc(i, a):
    return ' class="is-acc"' if i == a else ""


def deco(body, vb="0 0 100 10", cls="fx-deco"):
    return f'<svg class="{cls}" viewBox="{vb}" preserveAspectRatio="none" aria-hidden="true" focusable="false">{body}</svg>'


def flow(f, lang):
    a = f.get("accent", -1)
    items = ""
    for i, nd in enumerate(f["nodes"]):
        sub = f'<p>{esc(tx(nd["sub"], lang))}</p>' if nd.get("sub") else ""
        tool = f'<small>{esc(tx(nd["tools"], lang))}</small>' if nd.get("tools") else ""
        items += f'<li{acc(i, a)}><strong>{esc(tx(nd["label"], lang))}</strong>{sub}{tool}</li>'
    return f'<ol class="fx-flow fx-n{len(f["nodes"])}">{items}</ol>'


def fanout(f, lang):
    a = f.get("accent")
    rows = ""
    for i, m in enumerate(f["middle"]):
        targets = ", ".join(tx(f["ends"][b], lang) for x, b in f["links"] if x == i)
        hl = ' class="is-acc"' if a is not None and a[0] == i else ""
        rows += f'<li{hl}><strong>{esc(tx(m, lang))}</strong><span>{esc(targets)}</span></li>'
    cols = f.get("cols", ["", "", ""])
    return (
        f'<div class="fx-fan"><p class="fx-src"><span class="fx-k">{esc(tx(cols[0], lang))}</span>{esc(tx(f["source"], lang))}</p>'
        f'<div class="fx-fan-out"><p class="fx-cols" aria-hidden="true"><span>{esc(tx(cols[1], lang))}</span><span>{esc(tx(cols[2], lang))}</span></p><ul>{rows}</ul></div></div>'
    )


def ladder(f, lang):
    a = f.get("accent", -1)
    items = ""
    for i, st in enumerate(f["steps"]):
        k = f'<span class="fx-k">{esc(tx(st["kicker"], lang))}</span>' if st.get("kicker") else ""
        items += f'<li{acc(i, a)}>{k}<strong>{esc(tx(st["label"], lang))}</strong><span class="fx-price">{esc(tx(st["price"], lang))}</span><p>{esc(tx(st["change"], lang))}</p></li>'
    return f'<ol class="fx-ladder fx-n{len(f["steps"])}">{items}</ol>'


def timeline(f, lang):
    a = f.get("accent", -1)
    items = "".join(
        f'<li{acc(i, a)}><span class="fx-k">{esc(tx(e["when"], lang))}</span><strong>{esc(tx(e["label"], lang))}</strong><p>{esc(tx(e["text"], lang))}</p></li>'
        for i, e in enumerate(f["events"])
    )
    return f'<ol class="fx-tl fx-n{len(f["events"])}">{items}</ol>'


def bars(f, lang):
    rows = f["rows"]
    mx = f.get("max") or max(r["value"] for r in rows)
    a = f.get("accent", -1)
    unit = tx(f.get("unit", ""), lang)
    items = ""
    for i, r in enumerate(rows):
        w = 100 * r["value"] / mx
        items += (
            f'<li{acc(i, a)}><span class="fx-bk">{esc(tx(r["label"], lang))}</span>'
            f'{deco(f"<rect class=\'fx-track\' width=\'100\' height=\'10\'/><rect class=\'fx-bar\' width=\'{w:.1f}\' height=\'10\'/>", cls="fx-bt")}'
            f'<span class="fx-bv">{esc(tx(r.get("show", r["value"]), lang))}{esc(unit)}</span></li>'
        )
    return f'<ul class="fx-bars">{items}</ul>'


def linechart(f, lang):
    xs = [tx(x, lang) for x in f["x"]]
    series = f.get("series", [])
    ymax = f.get("ymax", 10)
    step = 100 / max(1, len(xs) - 1)
    grid = "".join(f'<path class="fx-grid" d="M0 {40 - 40 * k / ymax:.2f}H100"/>' for k in range(0, ymax + 1, max(1, ymax // 5)))
    lines = ""
    for si, s in enumerate(series):
        pts = " ".join(f"{i * step:.2f},{40 - 40 * v / ymax:.2f}" for i, v in enumerate(s["values"]) if v is not None)
        lines += f'<polyline class="fx-line fx-s{si}" points="{pts}" vector-effect="non-scaling-stroke"/>'
    chart = deco(grid + lines, "0 -2 100 44", "fx-chart")
    if not series:
        return f'<div class="fx-linewrap">{chart}<p class="fx-empty"><strong>{esc(tx(f["empty"], lang))}</strong> {esc(tx(f.get("empty_sub", ""), lang))}</p></div>'
    head = "".join(f'<th scope="col">{esc(x)}</th>' for x in xs)
    body = "".join(
        f'<tr><th scope="row"><i class="fx-sw fx-s{si}" aria-hidden="true"></i>{esc(tx(s["name"], lang))}</th>'
        + "".join(f"<td>{NODATA[lang] if v is None else v}</td>" for v in s["values"])
        + "</tr>"
        for si, s in enumerate(series)
    )
    return f'<div class="fx-linewrap">{chart}<table class="fx-data"><thead><tr><th scope="col"><span class="sr-only">{"Série" if lang == "fr" else "Series"}</span></th>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def anatomy(f, lang):
    a = f.get("accent", -1)
    items = "".join(f'<li{acc(i, a)}><strong>{esc(tx(b["label"], lang))}</strong><p>{esc(tx(b["note"], lang))}</p></li>' for i, b in enumerate(f["blocks"]))
    return f'<ol class="fx-anat">{items}</ol>'


def cycle(f, lang):
    a = f.get("accent", -1)
    items = "".join(f'<li{acc(i, a)}><span class="fx-k">{esc(tx(s["when"], lang))}</span><strong>{esc(tx(s["label"], lang))}</strong></li>' for i, s in enumerate(f["steps"]))
    center = f'<p class="fx-center">{esc(tx(f["center"], lang))}</p>' if f.get("center") else ""
    loop = deco('<path class="fx-loop" d="M98 2V8H2V2"/>', "0 0 100 10", "fx-return")
    return f'<div class="fx-cyc">{center}<ol class="fx-cycle fx-n{len(f["steps"])}">{items}</ol>{loop}</div>'


KINDS = {"flow": flow, "fanout": fanout, "ladder": ladder, "timeline": timeline, "bars": bars, "line": linechart, "anatomy": anatomy, "cycle": cycle}


def make(fid):
    def render(lang):
        f = DATA[fid]
        tag = f.get("tag")
        label = f'<span class="fx-tag">{TAG[lang][tag]}</span>' if tag else ""
        cap = tx(f.get("caption", ""), lang)
        return f'<figure class="fig fig-{f["kind"]}">{label}{KINDS[f["kind"]](f, lang)}<figcaption>{esc(cap)}</figcaption></figure>'
    return render


VISUALS = {"fig-" + k: make(k) for k in list(DATA) + ["proof-chart"]}
