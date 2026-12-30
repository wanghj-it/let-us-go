"""把白底立绘抠成透明底 WebP。

只删除与画面边缘连通的近白色区域，人物身上的白色（白大褂、白衬衫）
因为被轮廓隔开而保留。
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SRC = Path("assets/characters")
OUT = Path("web/src/chars")
MARK = (255, 0, 255)
THRESH = 58
# 右下角「豆包AI生成」水印占底部约 5%，直接裁掉
CROP_BOTTOM = 0.06


def cutout(path: Path, target_height: int = 1100) -> Image.Image:
    im = Image.open(path).convert("RGB")
    w, h = im.size
    im = im.crop((0, 0, w, round(h * (1 - CROP_BOTTOM))))
    w, h = im.size

    # 沿四条边撒种子点，让背景从任意边缘都能进入
    seeds = [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]
    seeds += [(x, 0) for x in range(0, w, 20)]
    seeds += [(x, h - 1) for x in range(0, w, 20)]
    seeds += [(0, y) for y in range(0, h, 20)]
    seeds += [(w - 1, y) for y in range(0, h, 20)]


    marked = im.copy()
    draw = ImageDraw.Draw(marked)
    for seed in seeds:
        if marked.getpixel(seed) != MARK:
            ImageDraw.floodfill(marked, seed, MARK, thresh=THRESH)

    arr = np.asarray(marked).astype(np.int16)
    is_bg = np.all(arr == np.array(MARK, dtype=np.int16), axis=2)
    alpha = np.where(is_bg, 0, 255).astype(np.uint8)

    # 软化硬边，去掉白边残留
    mask = Image.fromarray(alpha, "L").filter(ImageFilter.GaussianBlur(1.6))
    alpha = np.asarray(mask).astype(np.float32)

    # 往人物内侧收 1px，压掉被模糊带进来的白边
    eroded = np.asarray(
        Image.fromarray(alpha.astype(np.uint8), "L").filter(ImageFilter.MinFilter(3))
    ).astype(np.float32)
    alpha = np.minimum(alpha, eroded + 40)

    out = np.dstack([np.asarray(im), alpha.clip(0, 255).astype(np.uint8)])
    rgba = Image.fromarray(out, "RGBA")

    # 裁掉透明留白，再按目标高度缩放
    box = rgba.getbbox()
    if box:
        rgba = rgba.crop(box)
    if rgba.height > target_height:
        ratio = target_height / rgba.height
        rgba = rgba.resize(
            (round(rgba.width * ratio), target_height), Image.LANCZOS
        )
    return rgba


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    total = 0
    for src in sorted(SRC.glob("*.png")):
        rgba = cutout(src)
        dst = OUT / (src.stem + ".webp")
        rgba.save(dst, "WEBP", quality=86, method=6)
        size = dst.stat().st_size
        total += size
        print(f"{src.name:26} -> {dst.name:26} {rgba.size} {size/1024:.0f}KB")
    print(f"total {total/1024/1024:.2f}MB")


if __name__ == "__main__":
    sys.exit(main())
