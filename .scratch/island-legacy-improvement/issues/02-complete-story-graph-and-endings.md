# 02: 补齐支线剧情图与全部结局走向

**What to build:** 作为玩家，无论沿哪条支线做选择，都能读到已命名却缺失的剧情，并通过真实决定达成不同走向的结局；作为维护者，剧情图完整可读，结局与终局节点一一对应。

**Blocked by:** 01

**Status:** resolved

- [x] 20 个命名剧情节点全部补齐，且均可从初始节点经选择路径到达
- [x] 剧情图静态校验通过：悬空选择去向为 0、不可达剧情节点为 0
- [x] 正义、宽恕、解除诅咒、悬案未决四条走向各有真实可达的终局节点与对应结局文案
- [x] 结局文案与终局节点一一对应，未被引用的结局文案已补齐去向或移除
- [x] 支线新增内容的选择效果与游戏状态结算规则保持一致，自动化测试全部通过（9/9）

## Answer

补齐 21 个剧情节点（含 `treasure_chamber` 通往的 `greed_curse`），全图 42 个节点，`validate_story_graph()` 返回悬空 0、不可达 0。新增 `reachable_nodes()`、`ending_node_for()` 并纳入测试。

5 个结局文案与终局节点一一对应：`justice_ending → good_ending`（正义）、`rebuild_ending → forgiveness_ending`（宽恕，新增结局文案）、`ghost_forgiveness → hidden_ending`（解除诅咒）、`peaceful_retirement → medium_ending`（悬案未决）、`greed_curse → bad_ending`（误入歧途）。`ghost_forgiveness` 移除死路选择，其余终局节点均无出边。

新节点只引用已有图片资源，不新增缺失音频引用；缺失音频降级仍归 06。原有 01 回归测试中把 `recent_death` 当作不存在节点的用例改用虚构哨兵名。

验证：`tests/test_story_flow.py` 9/9 通过。
