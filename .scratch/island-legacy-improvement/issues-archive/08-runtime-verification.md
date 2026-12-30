What to build: 打通可重复的运行验证环境，实际启动游戏并走通开局与一次完整结局。
Blocked by: 01, 03
Status: needs-triage

## 证据（已验证 / 待验证）

系统 Python 3.13.14 未安装 `pygame`（`ModuleNotFoundError: No module named 'pygame'`）；项目内有 `.venv/`，其中依赖是否已安装**待验证**。因此目前所有结论来自静态检查与数据遍历，尚未实机运行过窗口。

## 验证

用确定可用的解释器执行 `run_game.py`，无未捕获异常；从 `start` 至少完成一条到结局的路径，并确认画面、文本、选项与存读档实际可用。
