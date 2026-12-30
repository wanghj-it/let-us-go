"""把剧情数据、表现配置与全部资源内嵌成单文件 HTML。"""
import base64
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]  # tools -> src -> web -> 项目根
SRC = ROOT / "web" / "src"
OUT = ROOT / "web" / "孤岛遗产（play）.html"

MIME = {".webp": "image/webp", ".mp4": "video/mp4"}


def data_uri(path: Path) -> str:
    mime = MIME[path.suffix]
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def collect_assets() -> dict:
    assets = {}
    for sub, prefix in (("bg", "backgrounds"), ("chars", "characters")):
        for f in sorted((SRC / sub).glob("*.webp")):
            assets[f"{prefix}/{f.stem}"] = data_uri(f)
    for f in sorted((SRC / "video").glob("*.mp4")):
        assets[f"video/{f.name}"] = data_uri(f)
    return assets


def main() -> int:
    sys.path.insert(0, str(SRC))
    from effects_config import CONFIG

    story = json.loads((SRC / "story.json").read_text(encoding="utf-8"))
    assets = collect_assets()

    html = (SRC / "template.html").read_text(encoding="utf-8")
    for marker, payload in (
        ("/*__STORY__*/null", json.dumps(story, ensure_ascii=False)),
        ("/*__EFFECTS__*/null", json.dumps(CONFIG, ensure_ascii=False)),
        ("/*__ASSETS__*/null", json.dumps(assets, ensure_ascii=False)),
    ):
        if marker not in html:
            print(f"missing marker {marker}")
            return 1
        html = html.replace(marker, payload)

    OUT.write_text(html, encoding="utf-8")
    size = OUT.stat().st_size
    print(f"assets: {len(assets)}")
    print(f"nodes {len(story['nodes'])} endings {len(story['endings'])} items {len(story['items'])}")
    print(f"{OUT} {size/1024/1024:.2f}MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
