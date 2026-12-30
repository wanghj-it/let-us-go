What to build: 让 `GameState.check_ending()` 的结局条件与 `story_data.py` 实际可产出的标记对齐，并修复结局画面的按键死循环。
Blocked by: 01
Status: needs-triage

## 证据（已验证）

`utils.py:113-148` 的 `check_ending()` 依赖 9 个 hidden_flags，其中只有 `saved_witness` 在剧情里能产出；`dagger_negotiation`、`pirate_intervention`、`destroy_treasure`、`accepted_cursed_item`、`attended_ritual`、`took_treasure`、`wrong_kill`、`correct_accusation` 全部无法产生。因此 good / bad / hidden 结局永不可达，满 8 次选择后只会固定进入 `medium_ending`。

`STORY_DATA` 里的 `justice_ending`、`redemption_ending`、`treasure_chamber`、`ghost_forgiveness` 与 `ENDINGS` 的四个结局没有连接。`game.py:603-608` 每帧检查结局，`show_ending()` 按空格/回车仅设 `waiting=False`，回到主循环后立刻再次触发结局。

## 验证

能从剧情分别走到 `ENDINGS` 中至少 good / bad / hidden / medium 四种结局；结局画面按空格或点击「重新开始」后不再自动重入结局。
