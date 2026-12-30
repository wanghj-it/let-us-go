What to build: 处理 26 项缺失音频引用——补齐素材或改为静默降级，避免每次切场景重复打印加载失败。
Blocked by: none
Status: needs-triage

## 证据（已验证）

剧情与 `ENDINGS` 共引用 16 首 BGM + 10 个 SFX，实际 `assets/music/` 仅有 `bgm_ancient.ogg`，`assets/sounds/` 为空。图片资源 11 背景 + 9 角色 + 6 UI 全部存在。

`game.py:197-211` 的 `play_music()` 对缺失文件打印警告，场景切换时会反复刷屏；`pygame.mixer.init()` 在无音频设备时的行为尚未验证。

## 验证

资源引用静态检查缺失项为 0（或显式降级清单为 0 警告）；无音频文件的环境下能正常启动并切换场景。
