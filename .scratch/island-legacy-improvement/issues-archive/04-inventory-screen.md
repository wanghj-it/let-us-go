What to build: 实现物品栏绘制并接入已有的 `K_i` 开关，按 `ITEMS` 展示物品名称与描述。
Blocked by: 01
Status: needs-triage

## 证据（已验证）

`game.py:67` 定义 `show_inventory`，`game.py:586-587` 用 `K_i` 切换，但绘制流程 `game.py:617-621` 没有任何物品栏绘制调用。`story_data.py` 的 6 种 `inventory_add` 与 `ITEMS` 的 6 个定义一一对应，数据完整但未展示。

## 验证

拿到任意物品后按 `I` 显示物品名与描述，再按 `I` 或 `ESC` 关闭；空背包也有明确提示。
