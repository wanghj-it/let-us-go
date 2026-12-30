# 孤岛遗产

互动推理游戏。你是三年前收到秦砚求救信、却把它塞进抽屉的侦探；如今登岛，等待你的是一桩被说成「诅咒」的命案，和四个各有隐瞒的人。

## 直接玩（网页版）

打开 [`web/孤岛遗产（play）.html`](web/孤岛遗产（play）.html)。单文件约 12 MB，双击即可，不需要安装、不需要联网。

- 数字键 `1`–`9` 或点击选项，空格跳过打字
- `I` 查看随身物品与岛上人物好感，`ESC` 菜单（存读档）
- 子时前只有 4 个行动点，岛上有 5 处可查地点（山洞需先拿到线索才出现），去了这处就漏那处

## 内容规模

- 84 个剧情节点、135 条选择、5 个结局、7 件可收集物品
- 四名岛上人物（秦婉儿、老祭司、林知衡、阿海）各有好感线：共情 / 坦诚 +1，施压 −1；好感 ≥2 解锁各人的「信任」话题，≥3 在结局追加专属尾声
- 子时对峙要先从三套说辞里找出破绽，再决定拿哪件证据出来

全剧情原文与分支标注见 [`整理-孤岛遗产全剧情20261230.md`](整理-孤岛遗产全剧情20261230.md)。

## Python 版（pygame）

剧情与网页版同源（`story_data.py` 由 `web/src/story.json` 生成）。

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS / Linux: source .venv/bin/activate
pip install -r requirements.txt
python run_game.py
```

测试：

```bash
.venv\Scripts\python.exe -m unittest discover -s tests
```

操作：鼠标点击或数字键 1–9 选择，空格跳过对话，`I` 物品栏，`ESC` 菜单，`Ctrl+S` / `Ctrl+L` 快速存读。

## 目录

| 路径 | 内容 |
|---|---|
| `web/孤岛遗产（play）.html` | 网页版成品（单文件） |
| `web/src/story.json` | 剧情数据源（节点、选择、条件、结局、物品、人物） |
| `web/src/template.html` | 网页版模板（界面、状态、判定） |
| `web/src/effects_config.py` | 特效、配乐与音效配方 |
| `web/src/tools/build.py` | 把 `story.json` + 模板 + 素材打包成单文件 HTML |
| `web/src/bg` `chars` `video` | 网页版用到的背景、立绘、视频素材 |
| `story_data.py` | Python 版剧情数据（与 `story.json` 同步） |
| `game.py` `utils.py` `config.py` | Python 版引擎 |
| `assets/` | Python 版原始素材（背景、立绘、音乐、音效、界面） |
| `tests/` | Python 版流程测试 |
| `docs/` `GLOSSARY.md` `AGENTS.md` | 领域文档、术语表、仓库约定 |
| `.scratch/island-legacy-improvement/` | 改版规格与历史票据 |

## 改剧情

1. 改 `web/src/story.json`
2. 在 `web/src` 下运行 `python tools/build.py`，重建 `web/孤岛遗产（play）.html`
3. Python 版需同步 `story_data.py`（节点、结局、物品、人物四份数据保持一致）

选项字段：`show_if` 控制显示条件（`has_item` / `has_flag` / `min_aff_*` / `min_ap` 等），`effects` 支持 `inventory_add`、`hidden_flags_add`、`morality`、`faction`、`ap`、`aff_<人物>`。
