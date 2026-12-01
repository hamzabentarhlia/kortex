import sys
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent.parent / "assets/img/stone"
for theme in ("dark", "light"):
    src = Image.open(root / f"stone-{theme}.png").convert("RGB")
    for width in (1600, 960):
        img = src if width == 1600 else src.resize((width, round(src.height * width / src.width)), Image.LANCZOS)
        base = root / f"stone-{theme}-{width}"
        img.save(f"{base}.avif", quality=48, speed=4)
        img.save(f"{base}.webp", quality=70, method=6)
        img.save(f"{base}.jpg", quality=72, optimize=True, progressive=True)
    (root / f"stone-{theme}.png").unlink()
for f in sorted(root.iterdir()):
    print(f.name, f.stat().st_size // 1024, "KB")
