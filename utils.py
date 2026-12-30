import json
from datetime import datetime
from typing import Dict, Any, List, Optional, Tuple
from pathlib import Path
from story_data import PEOPLE, STORY_DATA


class UnknownSceneNodeError(Exception):
    """选择指向不存在的剧情节点。"""


class GameState:
    """游戏状态管理器"""

    def __init__(self):
        self.reset()

    def reset(self):
        # 核心状态
        self.current_node = "start"
        self.visited_nodes = ["start"]
        self.choices_history = []

        # 游戏进程
        self.inventory = []
        self.hidden_flags = []
        self.morality = 0
        self.faction = None
        self.ap = 4
        self.affection = {who: 0 for who in PEOPLE}
        self.game_start_time = datetime.now()

    def test_cond(self, cond) -> bool:
        """判定 show_if / routes.when / epilogue.when 条件。"""
        if not cond:
            return True
        if isinstance(cond, list):
            return all(self.test_cond(c) for c in cond)
        for key, value in cond.items():
            if key == "all":
                if not all(self.test_cond(c) for c in value):
                    return False
            elif key == "any":
                if not any(self.test_cond(c) for c in value):
                    return False
            elif key == "has_item":
                if not self.has_item(value):
                    return False
            elif key == "not_item":
                if self.has_item(value):
                    return False
            elif key == "has_flag":
                if not self.has_flag(value):
                    return False
            elif key == "not_flag":
                if self.has_flag(value):
                    return False
            elif key == "min_morality":
                if self.morality < value:
                    return False
            elif key == "max_morality":
                if self.morality > value:
                    return False
            elif key == "min_ap":
                if self.ap < value:
                    return False
            elif key == "max_ap":
                if self.ap > value:
                    return False
            elif key.startswith("min_aff_"):
                if self.affection.get(key[8:], 0) < value:
                    return False
            elif key.startswith("max_aff_"):
                if self.affection.get(key[8:], 0) > value:
                    return False
            else:
                raise ValueError(f"不支持的条件: {key}")
        return True

    def available_choices(self, node: Dict[str, Any]) -> List[Dict[str, Any]]:
        """按当前状态过滤出可显示的选择。"""
        return [c for c in node.get("choices", []) if self.test_cond(c.get("show_if"))]

    def resolve_node(self, node_id: str) -> str:
        """沿 routes 自动跳转，返回最终停留的剧情节点编号。"""
        for _ in range(20):
            routes = STORY_DATA.get(node_id, {}).get("routes")
            if not routes:
                return node_id
            for route in routes:
                if self.test_cond(route.get("when")):
                    node_id = route["to"]
                    break
            else:
                return node_id
        return node_id

    def apply_choice(self, choice: Dict[str, Any]) -> str:
        """结算一条选择：施加效果、记录历史并推进到下一剧情节点。"""
        next_node = choice["next_node"]
        if next_node not in STORY_DATA:
            raise UnknownSceneNodeError(next_node)

        self.choices_history.append({
            "node": self.current_node,
            "choice": choice["text"]
        })

        for effect, value in choice.get("effects", {}).items():
            if effect == "inventory_add":
                self.add_to_inventory(value)
            elif effect == "hidden_flags_add":
                self.add_hidden_flag(value)
            elif effect == "morality":
                self.modify_morality(value)
            elif effect == "faction":
                self.faction = value
            elif effect == "ap":
                self.ap = max(0, self.ap + value)
            elif effect.startswith("aff_"):
                who = effect[4:]
                if who not in PEOPLE:
                    raise ValueError(f"不支持的人物: {who}")
                self.affection[who] = self.affection.get(who, 0) + value
            else:
                raise ValueError(f"不支持的效果: {effect}")

        self.current_node = self.resolve_node(next_node)
        if self.current_node not in self.visited_nodes:
            self.visited_nodes.append(self.current_node)
        return self.current_node

    def add_to_inventory(self, item_id: str):
        """添加物品到背包"""
        if item_id not in self.inventory:
            self.inventory.append(item_id)
            print(f"[系统] 获得物品: {item_id}")

    def remove_from_inventory(self, item_id: str):
        """从背包移除物品"""
        if item_id in self.inventory:
            self.inventory.remove(item_id)

    def has_item(self, item_id: str) -> bool:
        """检查是否有某物品"""
        return item_id in self.inventory

    def add_hidden_flag(self, flag: str):
        """添加隐藏标记"""
        if flag not in self.hidden_flags:
            self.hidden_flags.append(flag)

    def has_flag(self, flag: str) -> bool:
        """检查是否有某标记"""
        return flag in self.hidden_flags

    def modify_morality(self, amount: int):
        """修改道德值"""
        self.morality += amount
        self.morality = max(-10, min(10, self.morality))

    def to_dict(self) -> Dict:
        """转换为字典（用于保存）"""
        return {
            "current_node": self.current_node,
            "visited_nodes": self.visited_nodes,
            "choices_history": self.choices_history,
            "inventory": self.inventory,
            "hidden_flags": self.hidden_flags,
            "morality": self.morality,
            "faction": self.faction,
            "ap": self.ap,
            "affection": dict(self.affection),
            "game_start_time": self.game_start_time.isoformat()
        }

    def from_dict(self, data: Dict):
        """从字典加载"""
        self.current_node = data.get("current_node", "start")
        self.visited_nodes = data.get("visited_nodes", [])
        self.choices_history = data.get("choices_history", [])
        self.inventory = data.get("inventory", [])
        self.hidden_flags = data.get("hidden_flags", [])
        self.morality = data.get("morality", 0)
        self.faction = data.get("faction")
        self.ap = data.get("ap", 4)
        saved_affection = data.get("affection", {})
        self.affection = {who: saved_affection.get(who, 0) for who in PEOPLE}

        time_str = data.get("game_start_time")
        if time_str:
            self.game_start_time = datetime.fromisoformat(time_str)
        else:
            self.game_start_time = datetime.now()


class SaveManager:
    """存档管理器"""
    SAVE_DIR = "saves"

    @classmethod
    def ensure_save_dir(cls):
        """确保存档目录存在"""
        Path(cls.SAVE_DIR).mkdir(exist_ok=True)

    @classmethod
    def get_save_files(cls) -> List[str]:
        """获取所有存档文件"""
        cls.ensure_save_dir()
        save_files = []
        for file in Path(cls.SAVE_DIR).iterdir():
            if file.suffix == '.json':
                save_files.append(file.name)
        return sorted(save_files)

    @classmethod
    def save_game(cls, game_state: GameState, slot: int = 0) -> bool:
        """保存游戏"""
        try:
            cls.ensure_save_dir()

            save_data = {
                "game_state": game_state.to_dict(),
                "save_time": datetime.now().isoformat(),
                "version": "1.0"
            }

            save_file = Path(cls.SAVE_DIR) / f"save_{slot}.json"
            with open(save_file, 'w', encoding='utf-8') as f:
                json.dump(save_data, f, ensure_ascii=False, indent=2)

            print(f"[存档] 游戏已保存到槽位 {slot}")
            return True
        except Exception as e:
            print(f"[存档错误] {e}")
            return False

    @classmethod
    def load_game(cls, slot: int = 0) -> Optional[GameState]:
        """加载游戏"""
        try:
            save_file = Path(cls.SAVE_DIR) / f"save_{slot}.json"
            if not save_file.exists():
                return None

            with open(save_file, 'r', encoding='utf-8') as f:
                save_data = json.load(f)

            game_state = GameState()
            game_state.from_dict(save_data["game_state"])

            print(f"[读档] 从槽位 {slot} 加载游戏")
            return game_state
        except Exception as e:
            print(f"[读档错误] {e}")
            return None

    @classmethod
    def delete_save(cls, slot: int) -> bool:
        """删除存档"""
        try:
            save_file = Path(cls.SAVE_DIR) / f"save_{slot}.json"
            if save_file.exists():
                save_file.unlink()
                return True
            return False
        except:
            return False

    @classmethod
    def quick_save(cls, game_state: GameState) -> bool:
        """快速存档（自动覆盖槽位0）"""
        return cls.save_game(game_state, 0)

    @classmethod
    def quick_load(cls) -> Optional[GameState]:
        """快速读档（从槽位0）"""
        return cls.load_game(0)


# 辅助函数
def rel_label(value: int) -> str:
    """好感档位文案。"""
    if value <= -2:
        return "疏远"
    if value == -1:
        return "冷淡"
    if value <= 1:
        return "中立"
    if value == 2:
        return "信任"
    return "托付"


def inventory_lines(item_ids: List[str], items: Dict[str, Dict]) -> List[str]:
    """构造物品栏要呈现的文本行；空背包返回提示。"""
    if not item_ids:
        return ["背包空空如也，尚未找到任何线索。"]

    lines = []
    for item_id in item_ids:
        item = items.get(item_id)
        if not item:
            continue
        lines.append(f"【{item['name']}】")
        lines.extend(item["description"].split("\n"))
    return lines


def wrap_text(text: str, font, max_width: int) -> List[str]:
    """按字符宽度折行，并保留显式换行。"""
    lines = []
    for paragraph in text.split("\n"):
        current = ""
        for char in paragraph:
            candidate = current + char
            if current and font.size(candidate)[0] > max_width:
                lines.append(current)
                current = char
            else:
                current = candidate
        lines.append(current)
    return lines


def format_time(seconds: float) -> str:
    """格式化时间"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)

    if hours > 0:
        return f"{hours}小时{minutes}分{secs}秒"
    elif minutes > 0:
        return f"{minutes}分{secs}秒"
    else:
        return f"{secs}秒"


def create_color_gradient(color1: Tuple[int, int, int],
                          color2: Tuple[int, int, int],
                          steps: int) -> List[Tuple[int, int, int]]:
    """创建颜色渐变"""
    gradient = []
    for i in range(steps):
        ratio = i / (steps - 1) if steps > 1 else 0
        r = int(color1[0] + (color2[0] - color1[0]) * ratio)
        g = int(color1[1] + (color2[1] - color1[1]) * ratio)
        b = int(color1[2] + (color2[2] - color1[2]) * ratio)
        gradient.append((r, g, b))
    return gradient