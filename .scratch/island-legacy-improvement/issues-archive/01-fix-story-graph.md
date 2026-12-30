What to build: 修复 `story_data.py` 中 20 处悬空 `next_node`，让每条选择都落到已定义节点。
Blocked by: none
Status: needs-triage

## 证据（已验证）

`STORY_DATA` 共 21 个节点，从 `start` 可达 19 个；20 条选择的 `next_node` 指向不存在的节点：

`recent_death`、`medical_records`、`investigate_alone`、`doctor_confronts_priest`、`visit_fisherman`、`notes_evidence`、`ritual_interrupted`、`ancient_map`、`ritual_completion`、`rescue_waner_urgent`、`more_evidence`、`chase_sequence`、`collect_audio_evidence`、`urgent_rescue_mission`、`priest_confession`、`doctor_confession`、`rebuild_ending`、`detective_continuation`、`moon_island_arrival`、`peaceful_retirement`。

`game.py:215-218` 对未知节点静默回落到 `start`，玩家走两步就会被送回开局。另有 `treasure_chamber`、`ghost_forgiveness` 两节点完全不可达。

## 验证

静态遍历 `STORY_DATA`：悬空 `next_node` 为 0、不可达节点为 0；从 `start` 沿任意选择路径推进不回落 `start`。
