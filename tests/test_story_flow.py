"""剧情图、状态结算与呈现的外部行为测试（不依赖窗口与音频）。"""

import tempfile
import unittest
from pathlib import Path

from story_data import (ENDINGS, ITEMS, PEOPLE, STORY_DATA, ending_for_node,
                        ending_node_for, reachable_nodes, validate_story_graph)
from utils import (GameState, SaveManager, UnknownSceneNodeError,
                   inventory_lines, rel_label, wrap_text)


def pick(state, next_node):
    """在当前可选项里按最终去向挑一条选择（允许经路由节点跳转）。"""
    node = STORY_DATA[state.current_node]
    for choice in state.available_choices(node):
        if choice["next_node"] == next_node:
            return choice
    for choice in state.available_choices(node):
        if state.resolve_node(choice["next_node"]) == next_node:
            return choice
    raise AssertionError(f"{state.current_node} 没有通向 {next_node} 的选择")


MAIN_PATH = [
    "priest_path", "curse_details", "priest_doubt", "waner_intro", "waner_soft",
    "explore_intro", "explore_hub", "study_hub", "study_night", "waner_night_care",
    "study_hub", "explore_hub", "coast_attack", "coast_help",
    "coast_talk", "ahai_reply_soft", "coast_choice", "coast_record", "explore_hub",
    "gathering_call", "showdown_1", "showdown_hit", "showdown_2", "all_confess",
    "justice_ending",
]


class TestChoiceSettlement(unittest.TestCase):
    def test_first_choice_applies_effect_and_advances_node(self):
        state = GameState()
        choice = STORY_DATA["start"]["choices"][0]

        next_node = state.apply_choice(choice)

        self.assertEqual(next_node, "priest_path")
        self.assertEqual(len(state.choices_history), 1)
        self.assertEqual(state.choices_history[0]["node"], "start")
        self.assertEqual(state.choices_history[0]["choice"], choice["text"])

    def test_unknown_next_node_is_rejected_explicitly(self):
        state = GameState()
        broken_choice = {"text": "指向缺失节点", "next_node": "__nonexistent_node__"}
        with self.assertRaises(UnknownSceneNodeError):
            state.apply_choice(broken_choice)
        self.assertEqual(state.current_node, "start")
        self.assertEqual(state.choices_history, [])


class TestMainLineEnding(unittest.TestCase):
    def test_main_path_reaches_ending_node_with_ending_text(self):
        state = GameState()
        for target in MAIN_PATH:
            self.assertEqual(state.apply_choice(pick(state, target)), target)

        ending = ending_for_node(state.current_node)
        self.assertIsNotNone(ending)
        self.assertEqual(ending["id"], "good_ending")
        self.assertEqual(state.visited_nodes[-1], "justice_ending")

    def test_route_node_goes_to_hall_when_ap_runs_out(self):
        state = GameState()
        state.ap = 0
        self.assertEqual(state.apply_choice({"text": "回枢纽", "next_node": "return_hub"}),
                         "gathering_call")

    def test_route_node_returns_to_hub_with_ap_left(self):
        state = GameState()
        state.ap = 2
        self.assertEqual(state.apply_choice({"text": "回枢纽", "next_node": "return_hub"}),
                         "explore_hub")


class TestEffectSettlement(unittest.TestCase):
    def test_morality_is_clamped_to_bounds(self):
        state = GameState()
        for _ in range(20):
            state.apply_choice({"text": "善行", "next_node": "start",
                                "effects": {"morality": 3}})
        self.assertEqual(state.morality, 10)
        for _ in range(20):
            state.apply_choice({"text": "恶行", "next_node": "start",
                                "effects": {"morality": -3}})
        self.assertEqual(state.morality, -10)

    def test_item_and_flag_do_not_duplicate(self):
        state = GameState()
        choice = {"text": "重复获得", "next_node": "start",
                  "effects": {"inventory_add": "bloody_dagger",
                              "hidden_flags_add": "saved_witness"}}
        for _ in range(3):
            state.apply_choice(choice)
        self.assertEqual(state.inventory, ["bloody_dagger"])
        self.assertEqual(state.hidden_flags, ["saved_witness"])

    def test_ap_is_clamped_at_zero(self):
        state = GameState()
        self.assertEqual(state.ap, 4)
        for _ in range(6):
            state.apply_choice({"text": "探查", "next_node": "start", "effects": {"ap": -1}})
        self.assertEqual(state.ap, 0)

    def test_affection_accumulates_per_person(self):
        state = GameState()
        self.assertEqual(state.affection, {who: 0 for who in PEOPLE})
        state.apply_choice({"text": "共情", "next_node": "start",
                            "effects": {"aff_waner": 1, "aff_doctor": -1}})
        state.apply_choice({"text": "共情", "next_node": "start",
                            "effects": {"aff_waner": 1}})
        self.assertEqual(state.affection["waner"], 2)
        self.assertEqual(state.affection["doctor"], -1)

    def test_unknown_person_is_rejected(self):
        state = GameState()
        with self.assertRaises(ValueError):
            state.apply_choice({"text": "错人", "next_node": "start",
                                "effects": {"aff_nobody": 1}})

    def test_show_if_filters_choices_by_affection(self):
        state = GameState()
        node = STORY_DATA["study_hub"]
        ids = [c["id"] for c in state.available_choices(node)]
        self.assertNotIn("ask_waner_trust", ids)

        state.affection["waner"] = 2
        ids = [c["id"] for c in state.available_choices(node)]
        self.assertIn("ask_waner_trust", ids)

    def test_trust_choice_hides_after_asked(self):
        state = GameState()
        state.affection["waner"] = 2
        state.add_hidden_flag("q_waner_trust")
        ids = [c["id"] for c in state.available_choices(STORY_DATA["study_hub"])]
        self.assertNotIn("ask_waner_trust", ids)


class TestStateBoundary(unittest.TestCase):
    def test_visited_nodes_are_tracked_by_state_settlement(self):
        state = GameState()
        path = ["priest_path", "curse_details", "priest_doubt", "waner_intro"]
        for target in path:
            state.apply_choice(pick(state, target))
        self.assertEqual(state.visited_nodes, ["start"] + path)

    def test_reset_returns_to_clean_initial_state(self):
        state = GameState()
        state.apply_choice(STORY_DATA["start"]["choices"][0])
        state.apply_choice({
            "text": "获得物品", "next_node": "curse_details",
            "effects": {"inventory_add": "bloody_dagger", "morality": -3,
                        "hidden_flags_add": "saved_ahai", "ap": -2, "aff_waner": 2}
        })
        state.reset()
        self.assertEqual(state.current_node, "start")
        self.assertEqual(state.visited_nodes, ["start"])
        self.assertEqual(state.choices_history, [])
        self.assertEqual(state.inventory, [])
        self.assertEqual(state.hidden_flags, [])
        self.assertEqual(state.morality, 0)
        self.assertEqual(state.ap, 4)
        self.assertEqual(state.affection, {who: 0 for who in PEOPLE})
        self.assertIsNone(state.faction)


class TestStoryGraph(unittest.TestCase):
    def test_no_dangling_or_unreachable_nodes(self):
        dangling, unreachable = validate_story_graph()
        self.assertEqual(dangling, [])
        self.assertEqual(unreachable, [])

    def test_all_ending_texts_have_reachable_ending_nodes(self):
        reachable = reachable_nodes()
        for ending_id in ("good_ending", "forgiveness_ending", "hidden_ending",
                          "bad_ending", "medium_ending"):
            node_id = ending_node_for(ending_id)
            self.assertIsNotNone(node_id, ending_id)
            self.assertIn(node_id, reachable)
            self.assertEqual(ending_for_node(node_id)["id"], ending_id)

    def test_trust_topics_need_affection_two(self):
        hubs = {
            "study_hub": ("ask_waner_trust", "min_aff_waner"),
            "altar_hub": ("ask_priest_trust", "min_aff_priest"),
            "clinic_hub": ("ask_doctor_trust", "min_aff_doctor"),
            "coast_choice": ("ask_ahai_trust", "min_aff_ahai"),
        }
        for hub_id, (choice_id, cond_key) in hubs.items():
            choice = next(c for c in STORY_DATA[hub_id]["choices"] if c["id"] == choice_id)
            self.assertEqual(choice["show_if"][cond_key], 2)
        for node_id in ("waner_trust", "priest_trust", "doctor_trust", "ahai_trust"):
            self.assertIn(node_id, STORY_DATA)


class TestInventory(unittest.TestCase):
    def test_all_inventory_effects_reference_defined_items(self):
        for node in STORY_DATA.values():
            for choice in node.get("choices", []):
                item_id = choice.get("effects", {}).get("inventory_add")
                if item_id is not None:
                    self.assertIn(item_id, ITEMS)

    def test_inventory_lines_show_item_name_and_description(self):
        item = ITEMS["bloody_dagger"]
        lines = inventory_lines(["bloody_dagger"], ITEMS)
        self.assertIn(f"【{item['name']}】", lines)
        self.assertTrue(any("匕首" in line for line in lines))

    def test_empty_inventory_shows_hint(self):
        lines = inventory_lines([], ITEMS)
        self.assertEqual(len(lines), 1)
        self.assertIn("尚未找到", lines[0])


class TestRelLabel(unittest.TestCase):
    def test_labels_by_affection_value(self):
        self.assertEqual(rel_label(-2), "疏远")
        self.assertEqual(rel_label(-1), "冷淡")
        self.assertEqual(rel_label(0), "中立")
        self.assertEqual(rel_label(2), "信任")
        self.assertEqual(rel_label(4), "托付")


class FakeFont:
    def size(self, text):
        return (len(text) * 20, 20)


class TestTextPresentation(unittest.TestCase):
    def test_chinese_wraps_by_width_without_spaces(self):
        text = "浓雾如厚重帷幔笼罩着破旧码头空气弥漫着海腥味"
        lines = wrap_text(text, FakeFont(), 100)
        self.assertEqual(len(lines), 5)
        self.assertEqual("".join(lines), text)
        self.assertTrue(all(len(line) <= 5 for line in lines))

    def test_explicit_line_breaks_are_preserved(self):
        text = "第一行文字\n第二行文字"
        self.assertEqual(wrap_text(text, FakeFont(), 100), ["第一行文字", "第二行文字"])

    def test_longest_story_text_wraps_without_losing_characters(self):
        longest = max(STORY_DATA.values(), key=lambda node: len(node.get("text", "")))
        lines = wrap_text(longest["text"], FakeFont(), 200)
        self.assertEqual("".join(lines).replace("\n", ""),
                         longest["text"].replace("\n", ""))


class TestEndingPresentation(unittest.TestCase):
    def test_ending_texts_are_not_duplicated_in_story_bodies(self):
        descriptions = {ending["description"] for ending in ENDINGS.values()}
        for node in STORY_DATA.values():
            self.assertNotIn(node.get("text", ""), descriptions)

    def test_epilogue_shows_only_with_high_affection(self):
        node = STORY_DATA["justice_ending"]
        low = GameState()
        self.assertEqual([e for e in node["epilogue"] if low.test_cond(e["when"])], [])
        high = GameState()
        high.affection["waner"] = 3
        matched = [e for e in node["epilogue"] if high.test_cond(e["when"])]
        self.assertEqual(len(matched), 1)


class TestSaveAndLoad(unittest.TestCase):
    def setUp(self):
        self.original_save_dir = SaveManager.SAVE_DIR

    def tearDown(self):
        SaveManager.SAVE_DIR = self.original_save_dir

    def test_save_round_trip_preserves_all_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            SaveManager.SAVE_DIR = tmp
            state = GameState()
            state.apply_choice(STORY_DATA["start"]["choices"][0])
            state.apply_choice({
                "text": "获得证物", "next_node": "curse_details",
                "effects": {"inventory_add": "bloody_dagger", "morality": -3,
                            "hidden_flags_add": "saved_ahai", "ap": -1, "aff_waner": 2}
            })

            self.assertTrue(SaveManager.quick_save(state))
            loaded = SaveManager.quick_load()

            self.assertIsNotNone(loaded)
            self.assertEqual(loaded.to_dict(), state.to_dict())

    def test_old_save_without_new_fields_loads_with_defaults(self):
        state = GameState()
        state.from_dict({"current_node": "start", "visited_nodes": ["start"],
                         "choices_history": [], "inventory": [], "hidden_flags": [],
                         "morality": 0, "faction": None})
        self.assertEqual(state.ap, 4)
        self.assertEqual(state.affection, {who: 0 for who in PEOPLE})

    def test_corrupted_save_returns_none_without_crashing(self):
        with tempfile.TemporaryDirectory() as tmp:
            SaveManager.SAVE_DIR = tmp
            SaveManager.ensure_save_dir()
            (Path(tmp) / "save_0.json").write_text("{ broken json", encoding="utf-8")
            self.assertIsNone(SaveManager.quick_load())


if __name__ == "__main__":
    unittest.main()
