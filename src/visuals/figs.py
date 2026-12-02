import html
import json
from pathlib import Path

DATA = json.loads((Path(__file__).resolve().parent.parent.parent / "data" / "figures.json").read_text(encoding="utf-8"))
TAG = {"en": {"example": "Example", "illustrative": "Illustrative", "real": "Data"}, "fr": {"example": "Exemple", "illustrative": "Illustratif", "real": "Données"}}
SEQ = [0]


def esc(s):
    return html.escape(str(s), quote=True)


def tx(v, lang):
    if isinstance(v, dict):
        return v.get(lang, v.get("en", ""))
    return v


def wrap_lines(text, width):
    words, lines, cur = str(text).split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def tspans(x, y, text, width, lh, cls="", anchor="start"):
    lines = wrap_lines(text, width)
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    c = f' class="{cls}"' if cls else ""
    return f'<text{c} x="{x}" y="{y}"{a}>' + "".join(f'<tspan x="{x}" dy="{0 if i == 0 else lh}">{esc(l)}</tspan>' for i, l in enumerate(lines)) + "</text>", len(lines)


def box(x, y, w, h, i, acc=False, cls=""):
    return f'<rect class="fx-n fx-box{" fx-acc" if acc else ""}{" " + cls if cls else ""}" style="--i:{i}" x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/>'


def line(d, i, acc=False, arrow=False):
    m = ' marker-end="url(#fx-arrow)"' if arrow else ""
    return f'<path class="fx-l{" fx-acc-l" if acc else ""}" style="--i:{i}" pathLength="1" d="{d}"{m}/>'


DEFS = '<defs><marker id="fx-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="fx-arrowhead"/></marker></defs>'


def svg(vb, body, title, desc, cls):
    SEQ[0] += 1
    n = SEQ[0]
    return (
        f'<svg class="fx-svg {cls}" viewBox="{vb}" role="img" aria-labelledby="fxt{n}{cls[-1]} fxd{n}{cls[-1]}">'
        f'<title id="fxt{n}{cls[-1]}">{esc(title)}</title><desc id="fxd{n}{cls[-1]}">{esc(desc)}</desc>{DEFS}{body}</svg>'
    )


def flow(f, lang):
    nodes = f["nodes"]
    n = len(nodes)
    acc = f.get("accent", -1)
    gap = 26
    w = (1000 - gap * (n - 1)) / n
    tall = 200 if any(nd.get("tools") for nd in nodes) else 150
    body = ""
    for i, nd in enumerate(nodes):
        x = i * (w + gap)
        body += box(x, 40, w, tall, i, i == acc)
        body += f'<text class="fx-k fx-n" style="--i:{i}" x="{x + 16}" y="68">{i + 1:02d}</text>'
        t, k = tspans(x + 16, 98, tx(nd["label"], lang), int(w / 11), 22, "fx-h fx-n")
        body += t.replace('class="fx-h fx-n"', f'class="fx-h fx-n" style="--i:{i}"')
        if nd.get("sub"):
            s, _ = tspans(x + 16, 98 + k * 22 + 8, tx(nd["sub"], lang), int(w / 8.2), 19, "fx-s fx-n")
            body += s.replace('class="fx-s fx-n"', f'class="fx-s fx-n" style="--i:{i}"')
        if nd.get("tools"):
            tl, _ = tspans(x + 16, 40 + tall - 22, tx(nd["tools"], lang), int(w / 8.5), 16, "fx-tool fx-n")
            body += tl.replace('class="fx-tool fx-n"', f'class="fx-tool fx-n" style="--i:{i}"')
        if i < n - 1:
            body += line(f"M{x + w + 2} {40 + tall / 2}H{x + w + gap - 4}", i, False, True)
    wide = svg(f"0 0 1000 {tall + 70}", body, tx(f["title"], lang), desc_of(f, lang), "fx-wide")
    nb, y = "", 10
    for i, nd in enumerate(nodes):
        lab, k = tspans(64, y + 30, tx(nd["label"], lang), 26, 22, "fx-h")
        sub, k2 = tspans(64, y + 30 + k * 22 + 4, tx(nd.get("sub", ""), lang), 36, 19, "fx-s") if nd.get("sub") else ("", 0)
        tools, k3 = tspans(64, y + 30 + k * 22 + 4 + k2 * 19 + 6, tx(nd.get("tools", ""), lang), 36, 16, "fx-tool") if nd.get("tools") else ("", 0)
        h = 30 + k * 22 + k2 * 19 + k3 * 16 + 26
        nb += box(48, y, 360, h, i, i == acc) + f'<text class="fx-k" x="0" y="{y + 30}">{i + 1:02d}</text>' + lab + sub + tools
        if i < n - 1:
            nb += line(f"M228 {y + h + 2}V{y + h + 22}", i, False, True)
        y += h + 26
    narrow = svg(f"0 0 420 {y}", nb, tx(f["title"], lang), desc_of(f, lang), "fx-narrow")
    return wide + narrow


def fanout(f, lang):
    src, mids, ends, links = f["source"], f["middle"], f["ends"], f["links"]
    acc = f.get("accent")
    my = [60 + i * (420 / max(1, len(mids) - 1)) for i in range(len(mids))]
    ey = [90 + i * (360 / max(1, len(ends) - 1)) for i in range(len(ends))]
    body = f'<text class="fx-col" x="90" y="24" text-anchor="middle">{esc(tx(f["cols"][0], lang))}</text><text class="fx-col" x="500" y="24" text-anchor="middle">{esc(tx(f["cols"][1], lang))}</text><text class="fx-col" x="880" y="24" text-anchor="middle">{esc(tx(f["cols"][2], lang))}</text>'
    body += f'<path class="fx-n fx-stone" style="--i:0" d="M12 236c4-26 34-40 78-40s84 10 92 34c8 22 6 56-4 76-10 24-46 34-90 34-40 0-68-10-74-34-6-22-6-46-2-70z"/>'
    t, _ = tspans(90, 262, tx(src, lang), 14, 20, "fx-h", "middle")
    body += t
    for i, m in enumerate(mids):
        body += line(f"M184 270C300 270 300 {my[i]} 412 {my[i]}", i)
        body += box(414, my[i] - 24, 172, 48, i + 1)
        body += f'<text class="fx-h fx-n" style="--i:{i + 1}" x="500" y="{my[i] + 6}" text-anchor="middle">{esc(tx(m, lang))}</text>'
    for j, e in enumerate(ends):
        body += f'<circle class="fx-n fx-box" style="--i:{j + 4}" cx="880" cy="{ey[j]}" r="28"/><text class="fx-s fx-n" style="--i:{j + 4}" x="880" y="{ey[j] + 48}" text-anchor="middle">{esc(tx(e, lang))}</text>'
    for k, (a, b) in enumerate(links):
        is_acc = acc is not None and [a, b] == acc
        body += line(f"M588 {my[a]}C720 {my[a]} 720 {ey[b]} 850 {ey[b]}", k + 2, is_acc)
    wide = svg("0 0 1000 540", body, tx(f["title"], lang), desc_of(f, lang), "fx-wide")
    rows = ""
    y = 10
    rows += f'<text class="fx-col" x="0" y="{y + 14}">{esc(tx(f["cols"][1], lang))}</text><text class="fx-col" x="420" y="{y + 14}" text-anchor="end">{esc(tx(f["cols"][2], lang))}</text>'
    y += 30
    for i, m in enumerate(mids):
        targets = [tx(ends[b], lang) for a, b in links if a == i]
        is_acc = acc is not None and acc[0] == i
        rows += box(0, y, 420, 60, i, is_acc) + f'<text class="fx-h" x="16" y="{y + 26}">{esc(tx(m, lang))}</text><text class="fx-s" x="16" y="{y + 47}">{esc(", ".join(targets))}</text>'
        y += 72
    narrow = svg(f"0 0 420 {y}", rows, tx(f["title"], lang), desc_of(f, lang), "fx-narrow")
    return wide + narrow


def ladder(f, lang):
    steps = f["steps"]
    n = len(steps)
    acc = f.get("accent", -1)
    w = 1000 / n - 14
    body = ""
    for i, s in enumerate(steps):
        x = i * (w + 14)
        h = 178 + i * 40
        y = 360 - h
        body += box(x, y, w, h, i, i == acc)
        body += f'<text class="fx-k fx-n" style="--i:{i}" x="{x + 14}" y="{y + 26}">{esc(tx(s.get("kicker", ""), lang))}</text>'
        body += f'<text class="fx-h fx-n fx-big" style="--i:{i}" x="{x + 14}" y="{y + 60}">{esc(tx(s["label"], lang))}</text>'
        body += f'<text class="fx-s fx-n fx-price" style="--i:{i}" x="{x + 14}" y="{y + 84}">{esc(tx(s["price"], lang))}</text>'
        t, _ = tspans(x + 14, y + 112, tx(s["change"], lang), int(w / 8.4), 18, "fx-s fx-n")
        body += t.replace('class="fx-s fx-n"', f'class="fx-s fx-n" style="--i:{i}"')
    body += line("M0 372H1000", 0)
    wide = svg("0 0 1000 380", body, tx(f["title"], lang), desc_of(f, lang), "fx-wide")
    nb, y = "", 0
    for i, s in enumerate(steps):
        ch, k = tspans(16 + i * 10, y + 70, tx(s["change"], lang), 38 - i, 18, "fx-s")
        h = 80 + k * 18
        nb += box(i * 10, y, 420 - i * 10, h, i, i == acc) + f'<text class="fx-h" x="{16 + i * 10}" y="{y + 28}">{esc(tx(s["label"], lang))}</text><text class="fx-s fx-price" x="{16 + i * 10}" y="{y + 50}">{esc(tx(s["price"], lang))}</text>' + ch
        y += h + 12
    narrow = svg(f"0 0 420 {y}", nb, tx(f["title"], lang), desc_of(f, lang), "fx-narrow")
    return wide + narrow


def timeline(f, lang):
    ev = f["events"]
    n = len(ev)
    acc = f.get("accent", -1)
    step = 1000 / n
    body = line("M0 70H1000", 0)
    for i, e in enumerate(ev):
        x = i * step + 10
        body += f'<circle class="fx-n fx-dot{" fx-acc" if i == acc else ""}" style="--i:{i}" cx="{x + 6}" cy="70" r="7"/>'
        body += f'<text class="fx-k fx-n" style="--i:{i}" x="{x}" y="40">{esc(tx(e["when"], lang))}</text>'
        t, k = tspans(x, 110, tx(e["label"], lang), int(step / 10.5), 22, "fx-h fx-n")
        body += t.replace('class="fx-h fx-n"', f'class="fx-h fx-n" style="--i:{i}"')
        s, _ = tspans(x, 110 + k * 22 + 6, tx(e["text"], lang), int(step / 8.3), 19, "fx-s fx-n")
        body += s.replace('class="fx-s fx-n"', f'class="fx-s fx-n" style="--i:{i}"')
    wide = svg("0 0 1000 260", body, tx(f["title"], lang), desc_of(f, lang), "fx-wide")
    nb, y = "", 0
    for i, e in enumerate(ev):
        lab, k = tspans(40, y + 42, tx(e["label"], lang), 30, 22, "fx-h")
        s, k2 = tspans(40, y + 42 + k * 22 + 4, tx(e["text"], lang), 40, 19, "fx-s")
        h = 42 + k * 22 + k2 * 19 + 24
        nb += f'<circle class="fx-dot{" fx-acc" if i == acc else ""}" cx="12" cy="{y + 14}" r="7"/><text class="fx-k" x="40" y="{y + 18}">{esc(tx(e["when"], lang))}</text>' + lab + s
        if i < n - 1:
            nb += f'<path class="fx-l" pathLength="1" d="M12 {y + 24}V{y + h + 4}"/>'
        y += h
    narrow = svg(f"0 0 420 {y}", nb, tx(f["title"], lang), desc_of(f, lang), "fx-narrow")
    return wide + narrow


def bars(f, lang):
    rows = f["rows"]
    mx = f.get("max") or max(r["value"] for r in rows)
    acc = f.get("accent", -1)
    unit = tx(f.get("unit", ""), lang)
    body, y = "", 10
    for i, r in enumerate(rows):
        wv = 600 * r["value"] / mx
        body += f'<text class="fx-s fx-n" style="--i:{i}" x="0" y="{y + 24}">{esc(tx(r["label"], lang))}</text>'
        body += f'<rect class="fx-n fx-track" style="--i:{i}" x="330" y="{y + 8}" width="600" height="22" rx="6"/>'
        body += f'<rect class="fx-n fx-bar{" fx-acc-fill" if i == acc else ""}" style="--i:{i};--w:{wv:.1f}px" x="330" y="{y + 8}" width="{wv:.1f}" height="22" rx="6"/>'
        body += f'<text class="fx-k fx-n" style="--i:{i}" x="{min(990, 340 + wv)}" y="{y + 24}">{esc(tx(r.get("show", r["value"]), lang))}{esc(unit)}</text>'
        y += 46
    wide = svg(f"0 0 1000 {y + 6}", body, tx(f["title"], lang), desc_of(f, lang), "fx-wide")
    nb, y = "", 6
    for i, r in enumerate(rows):
        wv = 340 * r["value"] / mx
        nb += f'<text class="fx-s" x="0" y="{y + 16}">{esc(tx(r["label"], lang))}</text><rect class="fx-track" x="0" y="{y + 26}" width="340" height="18" rx="5"/><rect class="fx-bar{" fx-acc-fill" if i == acc else ""}" x="0" y="{y + 26}" width="{wv:.1f}" height="18" rx="5"/><text class="fx-k" x="{min(410, wv + 8):.0f}" y="{y + 40}">{esc(tx(r.get("show", r["value"]), lang))}{esc(unit)}</text>'
        y += 60
    narrow = svg(f"0 0 420 {y}", nb, tx(f["title"], lang), desc_of(f, lang), "fx-narrow")
    return wide + narrow


def linechart(f, lang):
    xs = [tx(x, lang) for x in f["x"]]
    series = f.get("series", [])
    ymax = f.get("ymax", 10)
    body = ""
    for k in range(0, ymax + 1, max(1, ymax // 5)):
        y = 300 - 260 * k / ymax
        body += f'<path class="fx-grid" d="M60 {y:.1f}H980"/><text class="fx-k" x="40" y="{y + 4:.1f}" text-anchor="end">{k}</text>'
    step = 920 / max(1, len(xs) - 1)
    for i, x in enumerate(xs):
        body += f'<text class="fx-k" x="{60 + i * step:.1f}" y="330" text-anchor="middle">{esc(x)}</text>'
    if not series:
        body += f'<text class="fx-h" x="520" y="160" text-anchor="middle">{esc(tx(f["empty"], lang))}</text>'
        t, _ = tspans(520, 190, tx(f.get("empty_sub", ""), lang), 70, 20, "fx-s", "middle")
        body += t
    for si, s in enumerate(series):
        pts = " ".join(f"{60 + i * step:.1f},{300 - 260 * v / ymax:.1f}" for i, v in enumerate(s["values"]) if v is not None)
        is_acc = si == f.get("accent", 0)
        body += f'<polyline class="fx-l{" fx-acc-l" if is_acc else " fx-l2"}" pathLength="1" style="--i:{si}" points="{pts}"/>'
        last = [(i, v) for i, v in enumerate(s["values"]) if v is not None][-1]
        body += f'<text class="fx-s" x="{min(990, 70 + last[0] * step):.1f}" y="{300 - 260 * last[1] / ymax + (-12 if is_acc else 24):.1f}" text-anchor="end">{esc(tx(s["name"], lang))}</text>'
    wide = svg("0 0 1000 340", body, tx(f["title"], lang), desc_of(f, lang), "fx-wide")
    narrow = svg("0 0 1000 340", body, tx(f["title"], lang), desc_of(f, lang), "fx-narrow fx-scale")
    return wide + narrow


def anatomy(f, lang):
    blocks = f["blocks"]
    acc = f.get("accent", -1)
    body, y = '<rect class="fx-frame" x="0" y="0" width="470" height="10" rx="0"/>', 30
    nb, ny = "", 0
    for i, b in enumerate(blocks):
        h = b.get("h", 54)
        body += box(20, y, 430, h, i, i == acc)
        body += f'<text class="fx-h fx-n" style="--i:{i}" x="36" y="{y + 30}">{esc(tx(b["label"], lang))}</text>'
        body += line(f"M452 {y + h / 2}H560", i, i == acc)
        t, k = tspans(574, y + h / 2 + 5, tx(b["note"], lang), 42, 19, "fx-s fx-n")
        body += t.replace('class="fx-s fx-n"', f'class="fx-s fx-n" style="--i:{i}"')
        y += h + 14
        note, k2 = tspans(16, ny + 50, tx(b["note"], lang), 40, 19, "fx-s")
        hh = 50 + k2 * 19 + 14
        nb += box(0, ny, 420, hh, i, i == acc) + f'<text class="fx-h" x="16" y="{ny + 28}">{esc(tx(b["label"], lang))}</text>' + note
        ny += hh + 10
    body = f'<rect class="fx-page" x="0" y="0" width="470" height="{y + 6}" rx="16"/>' + body
    wide = svg(f"0 0 1000 {y + 10}", body, tx(f["title"], lang), desc_of(f, lang), "fx-wide")
    narrow = svg(f"0 0 420 {ny}", nb, tx(f["title"], lang), desc_of(f, lang), "fx-narrow")
    return wide + narrow


def cycle(f, lang):
    import math

    steps = f["steps"]
    n = len(steps)
    acc = f.get("accent", -1)
    cx, cy, r = 500, 230, 170
    body = f'<circle class="fx-ring" cx="{cx}" cy="{cy}" r="{r}"/>'
    if f.get("center"):
        t, _ = tspans(cx, cy, tx(f["center"], lang), 18, 22, "fx-h", "middle")
        body += t
    for i, s in enumerate(steps):
        a = -math.pi / 2 + i * 2 * math.pi / n
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        body += f'<circle class="fx-n fx-dot{" fx-acc" if i == acc else ""}" style="--i:{i}" cx="{x:.1f}" cy="{y:.1f}" r="9"/>'
        side = "start" if math.cos(a) > 0.2 else "end" if math.cos(a) < -0.2 else "middle"
        tx_ = x + (24 if side == "start" else -24 if side == "end" else 0)
        ty_ = y + (6 if side != "middle" else (-24 if math.sin(a) < 0 else 36))
        body += f'<text class="fx-k fx-n" style="--i:{i}" x="{tx_:.1f}" y="{ty_ - 22:.1f}" text-anchor="{side}">{esc(tx(s["when"], lang))}</text>'
        t, _ = tspans(round(tx_, 1), round(ty_, 1), tx(s["label"], lang), 26, 20, "fx-h fx-n", side)
        body += t.replace('class="fx-h fx-n"', f'class="fx-h fx-n" style="--i:{i}"')
    wide = svg("0 0 1000 460", body, tx(f["title"], lang), desc_of(f, lang), "fx-wide")
    nb, y = "", 0
    for i, s in enumerate(steps):
        nb += f'<circle class="fx-dot{" fx-acc" if i == acc else ""}" cx="12" cy="{y + 16}" r="7"/><text class="fx-k" x="36" y="{y + 12}">{esc(tx(s["when"], lang))}</text><text class="fx-h" x="36" y="{y + 34}">{esc(tx(s["label"], lang))}</text>'
        y += 56
    narrow = svg(f"0 0 420 {y}", nb, tx(f["title"], lang), desc_of(f, lang), "fx-narrow")
    return wide + narrow


def desc_of(f, lang):
    if f.get("desc"):
        return tx(f["desc"], lang)
    parts = []
    for key in ("nodes", "steps", "events", "rows", "blocks"):
        for i, it in enumerate(f.get(key, [])):
            bits = [tx(it.get(k), lang) for k in ("when", "label", "price", "sub", "change", "text", "note", "tools") if it.get(k) is not None]
            if key == "rows":
                bits.append(str(tx(it.get("show", it["value"]), lang)) + tx(f.get("unit", ""), lang))
            parts.append(f"{i + 1}. " + ", ".join(str(b) for b in bits if b))
    if f.get("middle"):
        for i, m in enumerate(f["middle"]):
            targets = [tx(f["ends"][b], lang) for a, b in f["links"] if a == i]
            parts.append(f"{tx(m, lang)}: {', '.join(targets)}")
    return " ".join(parts)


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
