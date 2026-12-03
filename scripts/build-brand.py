import re
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

root = Path(__file__).resolve().parent.parent
font = TTFont(root / "assets/fonts/instrument-serif.woff2")
glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
upm = font["head"].unitsPerEm
cap = font["OS/2"].sCapHeight
track = 0.08 * upm


def outline(text):
    x, parts = 0.0, []
    for ch in text:
        name = cmap[ord(ch)]
        pen = SVGPathPen(glyphs)
        glyphs[name].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
        parts.append(pen.getCommands())
        x += glyphs[name].width + track
    d = re.sub(r"-?\d+\.\d+", lambda m: str(round(float(m.group(0)))), " ".join(parts))
    return d, round(x - track)


d, width = outline("ECHOLITH")
pad = 8
wordmark = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {-cap - pad} {width} {cap + 2 * pad}" fill="currentColor" role="img" aria-label="Echolith"><path d="{d}"/></svg>'
def bar(y, w, opacity=""):
    h, cut = 3.8, 2.4
    op = f' opacity="{opacity}"' if opacity else ""
    return f'<path d="M6 {y}h{w}l-{cut} {h}H6z"{op}/>'


bars = bar(7, 20) + bar(14.1, 14.5, ".72") + bar(21.2, 9, ".44")
monogram = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="currentColor" role="img" aria-label="Echolith">{bars}</svg>'
favicon = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#0D2621"/>'
    '<g fill="#F3EEE3">' + bars.replace('<path ', '<path fill="#F2B035" ', 1) + '</g></svg>'
)
lockup_w = 40 + width * 24 / (cap + 2 * pad) + 4
scale = 24 / (cap + 2 * pad)
logo = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {lockup_w:.0f} 32" fill="#F3EEE3" role="img" aria-label="Echolith">'
    f'<g>{bars}</g><g transform="translate(40 4) scale({scale:.5f}) translate(0 {cap + pad})"><path d="{d}"/></g></svg>'
)
out = root / "assets/brand"
out.mkdir(parents=True, exist_ok=True)
(out / "wordmark.svg").write_text(wordmark + "\n", encoding="utf-8")
(out / "monogram.svg").write_text(monogram + "\n", encoding="utf-8")
(root / "favicon.svg").write_text(favicon + "\n", encoding="utf-8")
(root / "logo.svg").write_text(logo + "\n", encoding="utf-8")
(root / "src/brand.py").write_text(
    "WORDMARK_PATH = " + repr(d) + "\nWORDMARK_VIEWBOX = " + repr(f"0 {-cap - pad} {width} {cap + 2 * pad}") + "\nMONOGRAM_BARS = " + repr(bars) + "\n",
    encoding="utf-8",
)
print("wordmark", width, len(d), "bytes")
