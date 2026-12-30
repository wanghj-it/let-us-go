import os
from pathlib import Path


class Config:
    # 窗口设置
    SCREEN_WIDTH = 1280
    SCREEN_HEIGHT = 720
    FPS = 60

    LAYOUT = {
        'text_box': (100, 50, SCREEN_WIDTH - 200, 340),
        'choice_width': 620,
        'choice_height': 62,
        'choice_gap': 12,
        'choice_start_y': 410,
        'text_line_height': 26,
        'inventory_box': (120, 100, SCREEN_WIDTH - 240, 580),
        'inventory_line_height': 26,
        'ending_box': (100, 50, SCREEN_WIDTH - 200, 560),
        'ending_button': (SCREEN_WIDTH - 270, SCREEN_HEIGHT - 120, 220, 65),
        'menu_box': (340, 160, 600, 400),
        'menu_item_offset_y': 90,
        'menu_item_height': 60,
    }

    # 颜色定义
    COLORS = {
        'bg': (20, 20, 30),
        'text': (240, 240, 220),  # 米黄色文字
        'text_shadow': (0, 0, 0, 150),  # 文字阴影
        'highlight': (180, 160, 100),  # 高亮色
        'choice_bg': (40, 40, 60, 200),  # 选择框背景
        'choice_hover': (60, 60, 90, 230),  # 选择框悬停
        'button': (80, 100, 150),  # 按钮颜色
        'button_hover': (100, 120, 180),  # 按钮悬停
        'morality_good': (100, 200, 100),  # 道德正值
        'morality_bad': (200, 100, 100),  # 道德负值
    }

    # 路径配置
    BASE_DIR = Path(__file__).parent
    ASSETS_DIR = BASE_DIR / "assets"

    # 游戏设置
    TEXT_SPEED = 3
    AUTO_SAVE = True
    DEBUG = False

    # 音效设置
    SOUND_VOLUME = 0.7
    MUSIC_VOLUME = 0.5

    @classmethod
    def get_asset_path(cls, asset_type, filename):
        """获取资源文件路径"""
        path = cls.ASSETS_DIR / asset_type / filename
        if not path.exists():
            path = cls.ASSETS_DIR / filename
        return path

    @classmethod
    def ensure_dirs(cls):
        """确保所有资源目录存在"""
        dirs = ['backgrounds', 'characters', 'ui', 'sounds', 'music']
        for d in dirs:
            (cls.ASSETS_DIR / d).mkdir(exist_ok=True)