import base64
import io
import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[2]
IN = ROOT / "media" / "incoming" / "images"
OUT = ROOT / "media" / "images"
CONF = json.loads((ROOT / "data" / "imagery.json").read_text(encoding="utf-8"))
FOCAL = json.loads((OUT / "focal.json").read_text(encoding="utf-8"))
WIDTHS = [640, 1024, 1600, 2560]
JPEG_W = 640
LONG_EDGE = 2560


def hex_rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)])


def to_lin(a):
    return np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)


def to_srgb(a):
    a = np.clip(a, 0, 1)
    return np.where(a <= 0.0031308, a * 12.92, 1.055 * a ** (1 / 2.4) - 0.055)


def grade(img, dark):
    g = CONF["grade"]
    a = np.asarray(img, dtype=np.float64) / 255
    lum = (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2])[..., None]
    mx, mn = a.max(axis=2, keepdims=True), a.min(axis=2, keepdims=True)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    keep = np.clip((sat - 0.25) / 0.35, 0, 1)
    ws = g["shadow_amount"] * (1 - lum) ** 2
    wh = g["highlight_amount"] * lum ** 2
    toned = a * (1 - ws - wh) + hex_rgb(g["shadow"]) * ws + hex_rgb(g["highlight"]) * wh
    out = toned * (1 - keep) + a * keep
    if dark:
        lin = to_lin(out) * 2 ** g["dark_ev"]
        lin = lin ** 1.08
        h, w = lin.shape[:2]
        yy, xx = np.mgrid[0:h, 0:w]
        r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / math.sqrt(2)
        lin = lin * (1 - g["vignette"] * np.clip(r, 0, 1) ** 2)[..., None]
        out = to_srgb(lin)
    return Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8))


def ratio(key):
    w, h = key.split("x")
    return int(w) / int(h)


def crop_box(size, key, focal):
    W, H = size
    r = ratio(key)
    if W / H > r:
        cw, ch = round(H * r), H
    else:
        cw, ch = W, round(W / r)
    fx, fy = focal
    x = min(max(round(fx * W - cw / 2), 0), W - cw)
    y = min(max(round(fy * H - ch / 2), 0), H - ch)
    return (x, y, x + cw, y + ch)


def master(entry):
    src = Image.open(IN / f"{entry['name']}.jpg").convert("RGB")
    W, H = src.size
    need = LONG_EDGE / max(W, H)
    for key, maxw in entry["crops"].items():
        x0, y0, x1, y1 = crop_box((W, H), key, FOCAL[entry["name"]])
        need = max(need, maxw / (x1 - x0))
    esr = IN / "esrgan" / f"{entry['name']}.png"
    if esr.exists():
        big = Image.open(esr).convert("RGB")
        method = f"Real-ESRGAN x4plus (ncnn, CPU Vulkan), then Lanczos to {need:.2f}x"
        return big.resize((round(W * need), round(H * need)), Image.LANCZOS), method, need
    up = src.resize((round(W * need), round(H * need)), Image.LANCZOS)
    up = up.filter(ImageFilter.UnsharpMask(radius=1.6, percent=55, threshold=2))
    return up, f"Lanczos {need:.2f}x with unsharp mask (radius 1.6, 55%)", need


def lqip(img):
    small = img.resize((24, max(1, round(24 * img.height / img.width))), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1))
    b = io.BytesIO()
    small.save(b, "JPEG", quality=40)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def main(only):
    index = {}
    log = []
    for entry in CONF["images"]:
        name = entry["name"]
        if only and name not in only:
            continue
        if not (IN / f"{name}.jpg").exists():
            print(f"skip {name}: no source in media/incoming/images/")
            continue
        for old in OUT.glob(f"{name}-*"):
            old.unlink()
        big, method, scale = master(entry)
        variants = ["dark"] if entry.get("dark_only") else ["light", "dark"]
        rec = {"method": method, "scale": round(scale, 2), "crops": {}}
        for key, maxw in entry["crops"].items():
            box = crop_box(big.size, key, FOCAL[name])
            base = big.crop(box)
            widths = [w for w in WIDTHS if w <= min(maxw, base.width)]
            crec = {"w": base.width, "h": base.height, "widths": widths, "lqip": {}, "jpeg": min(JPEG_W, widths[-1])}
            for v in variants:
                graded = grade(base, v == "dark")
                crec["lqip"][v] = lqip(graded)
                for w in widths:
                    im = graded.resize((w, round(w / ratio(key))), Image.LANCZOS)
                    stem = OUT / f"{name}-{key}-{v}-{w}"
                    im.save(f"{stem}.avif", quality=50, speed=4)
                    if w <= 1024:
                        im.save(f"{stem}.webp", quality=75, method=6)
                    if w == crec["jpeg"]:
                        im.save(f"{stem}.jpg", quality=74, optimize=True, progressive=True)
            rec["crops"][key] = crec
        index[name] = rec
        log.append(f"{name}: {method}")
        print(f"ok {name} ({method})")
    path = OUT / "index.json"
    prev = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    prev.update(index)
    path.write_text(json.dumps(prev, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(set(sys.argv[1:]))
