"""把背景图压成 1600 宽 WebP。

背景只做暗化叠加，不透明通道无意义，统一转 RGB。
"""
import sys
from pathlib import Path

from PIL import Image

SRC = Path("assets/backgrounds")
OUT = Path("web/src/bg")
TARGET_WIDTH = 1600


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    total = 0
    for src in sorted(SRC.glob("*.png")):
        im = Image.open(src).convert("RGB")
        if im.width > TARGET_WIDTH:
            ratio = TARGET_WIDTH / im.width
            im = im.resize(
                (TARGET_WIDTH, round(im.height * ratio)), Image.LANCZOS
            )
        dst = OUT / (src.stem + ".webp")
        im.save(dst, "WEBP", quality=80, method=6)
        size = dst.stat().st_size
        total += size
        print(f"{src.name:24} -> {dst.name:24} {im.size} {size/1024:.0f}KB")
    print(f"total {total/1024/1024:.2f}MB")


if __name__ == "__main__":
    sys.exit(main())
