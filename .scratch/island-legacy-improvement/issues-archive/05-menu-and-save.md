What to build: 实现 ESC 菜单界面并接入 `SaveManager` 的存读档，与 `run_game.py:89-98` 的控制说明对齐。
Blocked by: none
Status: needs-triage

## 证据（已验证）

`run_game.py` 声明「ESC 打开菜单 / Ctrl+S 快速保存 / Ctrl+L 快速读取」，但 `game.py:571-572` 的 `K_ESCAPE` 直接 `running = False` 退出；`show_menu` 从未使用。`utils.py:326-407` 已实现 `SaveManager.save_game` / `load_game` / `quick_save` / `quick_load`，均未接入。`Config.AUTO_SAVE = True` 也无对应逻辑。

`run_game.py:104-107` 重复 `import game` 两次。

## 验证

ESC 打开菜单而非退出；Ctrl+S 存档后推进剧情，Ctrl+L 能回到同一节点与相同道德值/背包/标记；菜单内可继续、读档、重开、退出。
