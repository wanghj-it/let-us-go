What to build: 决定 `AIManager` / `AchievementManager` / `check_requirements` / 信任度与统计字段的取舍——要么接入玩法，要么从启动说明中移除对应声明。
Blocked by: 05
Status: needs-triage

## 证据（已验证）

`run_game.py:95` 声明「A - AI对话模式」，但 `game.py` 无 `K_a` 处理；`utils.py` 的 `AIManager`、`AchievementManager`、`GameState.check_requirements()`、`modify_trust()` 以及 `evidence_found` / `people_saved` / `secrets_discovered` / `character_trust` 均只定义、无调用点；`game.py:263-273` 只消费 `inventory_add`、`hidden_flags_add`、`morality`、`faction` 四种效果。

`AIManager` 读取 `.env` 中的 `QWEN_API_KEY` 请求 dashscope（密钥内容未读取、未外发，该路径尚未运行验证）。

## 验证

启动器控制说明与 game.py 的实际按键一一对应；被保留的管理器至少有一条可演示的触发路径，被裁剪的声明已从帮助文案移除。
