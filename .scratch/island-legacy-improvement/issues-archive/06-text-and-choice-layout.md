What to build: 修复中文文本换行与截断，并统一文本/选项布局常量，避免绘制与点击判定不同步。
Blocked by: none
Status: needs-triage

## 证据（已验证）

`utils.py:511-531` 的 `wrap_text()` 按空格分词，中文剧情文本几乎不含空格，整段被当成一个超宽词，无法正确折行。`game.py:359` 只绘制 `lines[:5]`，超出部分直接丢弃。`draw_choices()` (`game.py:387-390`) 与 `run()` 的点击判定 (`game.py:591-597`) 各自硬编码 `width=620, height=62, start_y=300`，选项文案不换行。

## 验证

最长剧情节点全文可读、无截断；所有选项文案完整显示且不超出按钮边界；点击判定与实际绘制矩形一致。
