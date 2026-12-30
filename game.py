#!/usr/bin/env python3
"""
《孤岛遗产》完整版
基于你的截图布局设计
"""

import pygame
import sys
import os
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any

from config import Config
from story_data import ITEMS, PEOPLE, STORY_DATA, ending_for_node
from utils import (GameState, SaveManager, UnknownSceneNodeError,
                   inventory_lines, rel_label, wrap_text)


class Game:
    def __init__(self):
        """初始化游戏"""
        # 确保资源目录
        Config.ensure_dirs()

        # 初始化pygame
        pygame.init()
        pygame.font.init()
        self.mixer_available = False
        try:
            pygame.mixer.init()
            self.mixer_available = True
            pygame.mixer.music.set_volume(Config.MUSIC_VOLUME)
        except Exception:
            self.mixer_available = False

        # 创建窗口
        os.environ['SDL_VIDEO_CENTERED'] = '1'
        self.screen = pygame.display.set_mode(
            (Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT),
            pygame.DOUBLEBUF
        )
        pygame.display.set_caption("孤岛遗产 - 迷雾之谜")

        # 加载高质量字体
        self.load_fonts()

        # 游戏状态
        self.clock = pygame.time.Clock()
        self.game_state = GameState()

        # 资源缓存
        self.images = {}
        self.sounds = {}
        self.current_bg = None
        self.current_char = None
        self.current_char_pos = "center"

        # 文本显示
        self.current_text = ""
        self.text_progress = 0
        self.text_speed = Config.TEXT_SPEED
        self.text_fully_displayed = False
        # 文字框位置：上方，基于截图布局
        self.text_box_rect = Config.LAYOUT['text_box']

        # 选择系统
        self.current_choices = []

        # 界面状态
        self.show_inventory = False
        self.show_menu = False
        self.menu_message = ""

        # 特效
        self.fade_alpha = 255
        self.fade_speed = 5

        # 加载初始场景
        self.load_current_scene()

        print("=" * 60)
        print("🎮 《孤岛遗产》完整版启动")
        print("🎨 基于截图布局优化")
        print(f"📖 剧情节点: {len(STORY_DATA)} 个")
        print("🎵 音效系统: 缺失资源静默降级")
        print("=" * 60)

    def load_fonts(self):
        """加载字体"""
        print("🔤 加载字体...")

        # 尝试加载中文字体
        font_paths = []
        if os.name == 'nt':
            windows_fonts = "C:/Windows/Fonts/"
            font_paths = [
                windows_fonts + "msyh.ttc",  # 微软雅黑
                windows_fonts + "simhei.ttf",  # 黑体
                windows_fonts + "simsun.ttc",  # 宋体
                windows_fonts + "msjh.ttc",  # 微软正黑
                None
            ]

        # 加载字体
        self.fonts = {}
        sizes = {'title': 36, 'large': 32, 'medium': 28, 'small': 24, 'tiny': 20}

        for name, size in sizes.items():
            font_loaded = False
            for path in font_paths:
                try:
                    if path and os.path.exists(path):
                        font = pygame.font.Font(path, size)
                        self.fonts[name] = font
                        print(f"✅ {name}: {os.path.basename(path)} 大小{size}")
                        font_loaded = True
                        break
                    elif path is None:
                        font = pygame.font.Font(None, size)
                        self.fonts[name] = font
                        print(f"⚠️ {name}: 默认字体 大小{size}")
                        font_loaded = True
                        break
                except:
                    continue

            if not font_loaded:
                font = pygame.font.Font(None, size)
                self.fonts[name] = font

        # 设置字体属性
        self.font_title = self.fonts.get('title', pygame.font.Font(None, 36))
        self.font_large = self.fonts.get('large', pygame.font.Font(None, 32))
        self.font_medium = self.fonts.get('medium', pygame.font.Font(None, 28))
        self.font_small = self.fonts.get('small', pygame.font.Font(None, 24))
        self.font_tiny = self.fonts.get('tiny', pygame.font.Font(None, 20))

    def load_image(self, path: str) -> Optional[pygame.Surface]:
        """加载图片"""
        if not path:
            return None

        if path in self.images:
            return self.images[path]

        try:
            full_path = Config.get_asset_path("", path)

            if not full_path.exists():
                base = str(full_path).rsplit('.', 1)[0]
                for ext in ['.png', '.jpg', '.jpeg']:
                    test = base + ext
                    if os.path.exists(test):
                        full_path = test
                        break

            if os.path.exists(full_path):
                image = pygame.image.load(str(full_path)).convert_alpha()

                if "background" in str(full_path).lower():
                    image = pygame.transform.smoothscale(image, (Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT))

                self.images[path] = image
                return image

        except Exception:
            pass

        self.images[path] = None
        return None

    def load_sound(self, path: str) -> Optional[pygame.mixer.Sound]:
        """加载音效"""
        if not path:
            return None

        if path in self.sounds:
            return self.sounds[path]

        try:
            full_path = Config.get_asset_path("", path)
            if full_path.exists():
                sound = pygame.mixer.Sound(str(full_path))
                sound.set_volume(Config.SOUND_VOLUME)
                self.sounds[path] = sound
                return sound
        except Exception:
            pass

        self.sounds[path] = None
        return None

    def play_sound(self, path: str):
        """播放音效"""
        if not path or not self.mixer_available:
            return
        sound = self.load_sound(path)
        if sound:
            try:
                sound.play()
            except Exception:
                pass

    def play_music(self, path: str, loop: bool = True):
        """播放背景音乐"""
        if not self.mixer_available:
            return
        if not path:
            pygame.mixer.music.stop()
            return

        try:
            full_path = Config.get_asset_path("", path)
            if full_path.exists():
                pygame.mixer.music.load(str(full_path))
                pygame.mixer.music.play(-1 if loop else 0)
        except Exception:
            pass

    def load_current_scene(self):
        """加载当前剧情节点"""
        if self.game_state.current_node not in STORY_DATA:
            raise UnknownSceneNodeError(self.game_state.current_node)
        self.game_state.current_node = self.game_state.resolve_node(self.game_state.current_node)
        scene = STORY_DATA[self.game_state.current_node]

        # 播放背景音乐
        if scene.get("music"):
            self.play_music(scene["music"])

        # 加载背景
        if scene.get("background"):
            self.current_bg = self.load_image(scene["background"])

        # 加载角色
        if scene.get("character"):
            self.current_char = self.load_image(scene["character"])
            self.current_char_pos = scene.get("character_pos", "center")
        else:
            self.current_char = None

        # 更新文本
        self.current_text = scene["text"]
        self.text_progress = 0
        self.text_fully_displayed = False
        self.current_choices = self.game_state.available_choices(scene)

        print(f"[剧情节点] {scene.get('title', scene['id'])}")

    def make_choice(self, choice_index: int):
        """做出选择"""
        if 0 <= choice_index < len(self.current_choices):
            choice = self.current_choices[choice_index]

            # 播放选择音效
            if choice.get("sound"):
                self.play_sound(choice["sound"])

            # 通过单一结算 seam 推进剧情节点
            try:
                self.game_state.apply_choice(choice)
            except UnknownSceneNodeError as e:
                self.current_text = f"剧情节点缺失：{e}（该选择尚未完成）"
                self.text_progress = len(self.current_text)
                self.text_fully_displayed = True
                self.current_choices = []
                print(f"❌ 剧情节点缺失: {e}")
                return

            self.load_current_scene()

    def draw_background(self):
        """绘制背景"""
        if self.current_bg:
            self.screen.blit(self.current_bg, (0, 0))
        else:
            self.screen.fill(Config.COLORS['bg'])

    def draw_character(self):
        """绘制角色"""
        if not self.current_char:
            return

        original_width, original_height = self.current_char.get_size()

        # 控制角色大小
        max_height = Config.SCREEN_HEIGHT * 0.4
        scale = min(max_height / original_height, 0.7)

        new_width = int(original_width * scale)
        new_height = int(original_height * scale)

        # 缩放
        char_image = pygame.transform.smoothscale(self.current_char, (new_width, new_height))

        # 放置位置
        if self.current_char_pos == "left":
            x = 50
            y = Config.SCREEN_HEIGHT - new_height - 240
        elif self.current_char_pos == "right":
            x = Config.SCREEN_WIDTH - new_width - 50
            y = Config.SCREEN_HEIGHT - new_height - 240
        else:  # center
            x = (Config.SCREEN_WIDTH - new_width) // 2
            y = Config.SCREEN_HEIGHT - new_height - 240

        # 阴影
        shadow_offset = 8
        for i in range(10, 0, -1):
            shadow_size = (new_width + i * 2, new_height + i * 2)
            temp_shadow = pygame.Surface(shadow_size, pygame.SRCALPHA)
            temp_shadow.fill((0, 0, 0, 20 - i * 2))
            self.screen.blit(temp_shadow, (x - i + shadow_offset, y - i + shadow_offset))

        # 绘制角色
        self.screen.blit(char_image, (x, y))

    def draw_text_box(self):
        """绘制对话框（上方位置）"""
        if not self.current_text or self.show_inventory or self.show_menu:
            return

        x, y, width, height = self.text_box_rect

        # 半透明背景
        text_bg = pygame.Surface((width, height), pygame.SRCALPHA)
        for i in range(height):
            alpha = 220 - (i * 50 // height)
            pygame.draw.line(text_bg, (0, 0, 0, alpha), (0, i), (width, i))
        self.screen.blit(text_bg, (x, y))

        # 边框
        pygame.draw.rect(self.screen, (200, 180, 120), (x, y, width, height), 3, border_radius=8)

        # 显示标题
        if self.game_state.current_node in STORY_DATA:
            scene = STORY_DATA[self.game_state.current_node]
            title = scene.get("title", "")
            if title:
                # 阴影
                title_shadow = self.font_medium.render(title, True, (0, 0, 0, 150))
                self.screen.blit(title_shadow, (x + 25, y + 18))
                # 主文字
                title_surface = self.font_medium.render(title, True, (220, 210, 180))
                self.screen.blit(title_surface, (x + 24, y + 17))

        # 显示文本
        display_text = self.current_text[:self.text_progress]
        lines = wrap_text(display_text, self.font_small, width - 60)

        line_height = Config.LAYOUT['text_line_height']
        max_lines = max(1, (height - 60) // line_height)
        text_y = y + 50
        for i, line in enumerate(lines[:max_lines]):
            if not line.strip():
                continue

            # 阴影
            shadow = self.font_small.render(line, True, (0, 0, 0, 180))
            self.screen.blit(shadow, (x + 25, text_y + i * line_height + 2))

            # 主文字
            try:
                text = self.font_small.render(line, True, (245, 240, 220))
            except:
                text = pygame.font.Font(None, 24).render(line, True, (245, 240, 220))
            self.screen.blit(text, (x + 24, text_y + i * line_height))

        # 操作提示
        if not self.text_fully_displayed:
            prompt = "▼ 按空格跳过"
        elif self.current_choices:
            prompt = "▼ 数字键1-5 / 鼠标点击选择"
        else:
            prompt = ""
        if prompt:
            prompt_shadow = self.font_tiny.render(prompt, True, (0, 0, 0, 150))
            prompt_text = self.font_tiny.render(prompt, True, (180, 170, 150))
            self.screen.blit(prompt_shadow, (x + width - 180, y + height - 22))
            self.screen.blit(prompt_text, (x + width - 181, y + height - 23))

    def draw_choices(self):
        """绘制选择项（中间位置）"""
        if not self.current_choices or not self.text_fully_displayed or self.show_inventory or self.show_menu:
            return

        choice_width = Config.LAYOUT['choice_width']
        choice_height = Config.LAYOUT['choice_height']
        start_y = Config.LAYOUT['choice_start_y']
        gap = Config.LAYOUT['choice_gap']

        for i, choice in enumerate(self.current_choices):
            y = start_y + i * (choice_height + gap)
            x = (Config.SCREEN_WIDTH - choice_width) // 2

            # 鼠标悬停检测
            mouse_pos = pygame.mouse.get_pos()
            is_hover = (x <= mouse_pos[0] <= x + choice_width and
                        y <= mouse_pos[1] <= y + choice_height)

            if is_hover:
                choice_color = (70, 70, 100, 240)
                border_color = (200, 180, 120)
            else:
                choice_color = (50, 50, 80, 220)
                border_color = (180, 160, 100)

            # 绘制选项背景
            choice_surf = pygame.Surface((choice_width, choice_height), pygame.SRCALPHA)
            choice_surf.fill(choice_color)

            # 圆角效果
            mask = pygame.Surface((choice_width, choice_height), pygame.SRCALPHA)
            pygame.draw.rect(mask, (255, 255, 255), (0, 0, choice_width, choice_height),
                             border_radius=10)
            choice_surf.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)

            self.screen.blit(choice_surf, (x, y))

            # 边框
            pygame.draw.rect(self.screen, border_color, (x, y, choice_width, choice_height),
                             2, border_radius=10)

            # 数字标识
            num_text = self.font_medium.render(f"{i + 1}.", True, (220, 200, 140))
            self.screen.blit(num_text, (x + 25, y + (choice_height - num_text.get_height()) // 2))

            # 选择文本
            choice_text = choice["text"]
            try:
                text_shadow = self.font_small.render(choice_text, True, (0, 0, 0, 150))
                text_main = self.font_small.render(choice_text, True, (240, 235, 220))
            except:
                text_shadow = pygame.font.Font(None, 24).render(choice_text, True, (0, 0, 0, 150))
                text_main = pygame.font.Font(None, 24).render(choice_text, True, (240, 235, 220))

            self.screen.blit(text_shadow, (x + 70, y + (choice_height - text_shadow.get_height()) // 2 + 1))
            self.screen.blit(text_main, (x + 69, y + (choice_height - text_main.get_height()) // 2))

    def draw_hud(self):
        """绘制HUD（道德值与行动点）"""
        # 道德值显示在左上角
        morality_width = 190
        morality_height = 30
        morality_x = 20
        morality_y = 20

        # 背景
        morality_bg = pygame.Surface((morality_width, morality_height), pygame.SRCALPHA)
        morality_bg.fill((40, 40, 60, 180))
        self.screen.blit(morality_bg, (morality_x, morality_y))

        # 边框
        pygame.draw.rect(self.screen, (180, 160, 100),
                         (morality_x, morality_y, morality_width, morality_height), 2, border_radius=4)

        # 文本
        morality_text = f"德: {self.game_state.morality:+d}  探查: {self.game_state.ap}"
        try:
            text_surface = self.font_tiny.render(morality_text, True, (240, 240, 220))
        except:
            text_surface = pygame.font.Font(None, 20).render(morality_text, True, (240, 240, 220))

        text_rect = text_surface.get_rect(center=(morality_x + morality_width // 2,
                                                  morality_y + morality_height // 2))
        self.screen.blit(text_surface, text_rect)

    def draw_inventory(self):
        """绘制物品栏界面状态"""
        if not self.show_inventory or self.show_menu:
            return

        x, y, width, height = Config.LAYOUT['inventory_box']
        panel = pygame.Surface((width, height), pygame.SRCALPHA)
        panel.fill((20, 20, 30, 235))
        self.screen.blit(panel, (x, y))
        pygame.draw.rect(self.screen, (200, 180, 120), (x, y, width, height), 3, border_radius=10)

        title = self.font_medium.render("物品栏", True, (220, 210, 180))
        self.screen.blit(title, (x + 24, y + 16))

        line_height = Config.LAYOUT['inventory_line_height']
        right_x = x + int(width * 0.58)
        max_lines = (height - 90) // line_height
        lines = []
        for line in inventory_lines(self.game_state.inventory, ITEMS):
            lines.extend(wrap_text(line, self.font_small, right_x - x - 44))
        for i, line in enumerate(lines[:max_lines]):
            text = self.font_small.render(line, True, (245, 240, 220))
            self.screen.blit(text, (x + 24, y + 70 + i * line_height))
        if len(lines) > max_lines:
            more = self.font_tiny.render("……", True, (180, 170, 150))
            self.screen.blit(more, (x + 24, y + 70 + max_lines * line_height))

        # 右栏：岛上的人
        ptitle = self.font_medium.render("岛上的人", True, (220, 210, 180))
        self.screen.blit(ptitle, (right_x, y + 16))
        for i, (who, name) in enumerate(PEOPLE.items()):
            v = self.game_state.affection.get(who, 0)
            line = f"{name} · {rel_label(v)} {v:+d}"
            text = self.font_small.render(line, True, (230, 225, 205))
            self.screen.blit(text, (right_x, y + 70 + i * line_height))

        hint = self.font_tiny.render("按 I 或 ESC 关闭", True, (180, 170, 150))
        self.screen.blit(hint, (x + width - 180, y + height - 26))

    def menu_item_rects(self):
        """返回菜单项的绘制与点击共用矩形。"""
        x, y, width, height = Config.LAYOUT['menu_box']
        offset = Config.LAYOUT['menu_item_offset_y']
        item_height = Config.LAYOUT['menu_item_height']
        return [pygame.Rect(x + 40, y + offset + i * item_height,
                            width - 80, item_height - 10)
                for i in range(4)]

    def draw_menu(self):
        """绘制菜单界面状态"""
        if not self.show_menu:
            return

        x, y, width, height = Config.LAYOUT['menu_box']
        panel = pygame.Surface((width, height), pygame.SRCALPHA)
        panel.fill((20, 20, 30, 240))
        self.screen.blit(panel, (x, y))
        pygame.draw.rect(self.screen, (200, 180, 120), (x, y, width, height), 3, border_radius=10)

        title = self.font_large.render("菜单", True, (220, 210, 180))
        self.screen.blit(title, (x + width // 2 - title.get_width() // 2, y + 24))

        mouse_pos = pygame.mouse.get_pos()
        for i, label in enumerate(["1. 继续游戏", "2. 读取存档", "3. 重新开始", "4. 退出游戏"]):
            rect = self.menu_item_rects()[i]
            color = (240, 235, 220) if rect.collidepoint(mouse_pos) else (210, 200, 180)
            text = self.font_medium.render(label, True, color)
            self.screen.blit(text, (rect.x + 24, rect.y + (rect.height - text.get_height()) // 2))

        if self.menu_message:
            msg = self.font_tiny.render(self.menu_message, True, (220, 150, 130))
            self.screen.blit(msg, (x + 60, y + height - 40))

    def handle_menu_action(self, action: str):
        """执行菜单操作，保持界面状态互斥。"""
        if action == "continue":
            self.show_menu = False
            self.menu_message = ""
        elif action == "load":
            loaded = SaveManager.quick_load()
            if loaded:
                self.game_state = loaded
                self.load_current_scene()
                self.show_menu = False
                self.menu_message = ""
            else:
                self.menu_message = "没有可用存档，或存档已损坏"
        elif action == "restart":
            self.game_state.reset()
            self.load_current_scene()
            self.show_menu = False
            self.menu_message = ""
        elif action == "quit":
            pygame.quit()
            sys.exit()

    def show_ending(self, ending_data: dict):
        """显示终局节点对应的结局文案"""

        # 播放结局音乐
        if ending_data.get("music"):
            self.play_music(ending_data["music"])

        # 绘制
        self.screen.fill((0, 0, 0))

        if ending_data.get("background"):
            bg = self.load_image(ending_data["background"])
            if bg:
                self.screen.blit(bg, (0, 0))

        # 结局框
        x, y, width, height = Config.LAYOUT['ending_box']

        # 背景
        ending_bg = pygame.Surface((width, height), pygame.SRCALPHA)
        ending_bg.fill((0, 0, 0, 220))
        self.screen.blit(ending_bg, (x, y))

        # 边框
        pygame.draw.rect(self.screen, (180, 160, 100, 200), (x, y, width, height), 4, border_radius=12)

        # 标题
        try:
            title = self.font_large.render(f"【{ending_data['name']}】", True, (220, 210, 180))
        except:
            title = pygame.font.Font(None, 36).render(f"【{ending_data['name']}】", True, (220, 210, 180))
        self.screen.blit(title, (x + width // 2 - title.get_width() // 2, y + 30))

        # 描述
        description = ending_data["description"]
        node = STORY_DATA.get(self.game_state.current_node, {})
        extras = [e["text"] for e in node.get("epilogue", [])
                  if self.game_state.test_cond(e.get("when"))]
        if extras:
            description += "\n\n" + "\n\n".join(extras)
        lines = wrap_text(description, self.font_small, width - 80)

        for i, line in enumerate(lines):
            # 阴影
            shadow = self.font_small.render(line, True, (0, 0, 0, 180))
            self.screen.blit(shadow, (x + 45, y + 96 + i * 26 + 2))

            # 文字
            try:
                text_surface = self.font_small.render(line, True, (245, 240, 220))
            except:
                text_surface = pygame.font.Font(None, 24).render(line, True, (245, 240, 220))
            self.screen.blit(text_surface, (x + 44, y + 96 + i * 26))

        # 重新开始按钮
        button_rect = pygame.Rect(Config.LAYOUT['ending_button'])

        # 按钮背景
        button_bg = pygame.Surface(button_rect.size, pygame.SRCALPHA)
        button_bg.fill((80, 100, 150, 220))
        self.screen.blit(button_bg, button_rect.topleft)

        # 边框
        pygame.draw.rect(self.screen, (180, 160, 100), button_rect, 3, border_radius=12)

        # 按钮文本
        try:
            button_text = self.font_medium.render("重新开始", True, (240, 240, 220))
        except:
            button_text = pygame.font.Font(None, 28).render("重新开始", True, (240, 240, 220))
        text_rect = button_text.get_rect(center=button_rect.center)
        self.screen.blit(button_text, text_rect)

        pygame.display.flip()

        # 等待选择
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if button_rect.collidepoint(event.pos):
                        self.play_sound("sounds/sfx_choice.ogg")
                        self.game_state.reset()
                        self.load_current_scene()
                        waiting = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()
                    elif event.key in [pygame.K_SPACE, pygame.K_RETURN]:
                        self.game_state.reset()
                        self.load_current_scene()
                        waiting = False

    def run(self):
        """主游戏循环"""
        running = True

        while running:
            ending = ending_for_node(self.game_state.current_node)
            if ending:
                self.show_ending(ending)
                continue

            # 事件处理
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    mods = pygame.key.get_mods()
                    if event.key == pygame.K_ESCAPE:
                        if self.show_inventory:
                            self.show_inventory = False
                        elif self.show_menu:
                            self.handle_menu_action("continue")
                        else:
                            self.show_menu = True

                    elif event.key == pygame.K_s and mods & pygame.KMOD_CTRL:
                        self.menu_message = "游戏已保存" if SaveManager.quick_save(self.game_state) else "保存失败"

                    elif event.key == pygame.K_l and mods & pygame.KMOD_CTRL:
                        self.handle_menu_action("load")
                        if self.menu_message:
                            self.show_menu = True

                    elif self.show_menu:
                        if event.key in [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4]:
                            self.handle_menu_action(
                                ["continue", "load", "restart", "quit"][event.key - pygame.K_1])

                    elif event.key == pygame.K_i:
                        self.show_inventory = not self.show_inventory

                    elif event.key == pygame.K_SPACE and not self.text_fully_displayed and not self.show_inventory:
                        self.text_progress = len(self.current_text)
                        self.text_fully_displayed = True

                    elif event.key in [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5,
                                       pygame.K_6, pygame.K_7, pygame.K_8, pygame.K_9] and self.text_fully_displayed and not self.show_inventory:
                        choice_index = event.key - pygame.K_1
                        if 0 <= choice_index < len(self.current_choices):
                            self.make_choice(choice_index)

                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if self.show_menu:
                        for i, rect in enumerate(self.menu_item_rects()):
                            if rect.collidepoint(event.pos):
                                self.handle_menu_action(
                                    ["continue", "load", "restart", "quit"][i])
                                break
                    elif self.text_fully_displayed and self.current_choices and not self.show_inventory:
                        choice_width = Config.LAYOUT['choice_width']
                        choice_height = Config.LAYOUT['choice_height']
                        start_y = Config.LAYOUT['choice_start_y']
                        gap = Config.LAYOUT['choice_gap']

                        for i in range(len(self.current_choices)):
                            y = start_y + i * (choice_height + gap)
                            x = (Config.SCREEN_WIDTH - choice_width) // 2
                            choice_rect = pygame.Rect(x, y, choice_width, choice_height)

                            if choice_rect.collidepoint(event.pos):
                                self.make_choice(i)
                                break

            # 更新文本
            if not self.text_fully_displayed:
                self.text_progress = min(self.text_progress + self.text_speed, len(self.current_text))
                if self.text_progress >= len(self.current_text):
                    self.text_fully_displayed = True

            # 绘制
            self.draw_background()
            self.draw_character()
            self.draw_text_box()
            self.draw_choices()
            self.draw_hud()
            self.draw_inventory()
            self.draw_menu()

            # 淡入效果
            if self.fade_alpha > 0:
                self.fade_alpha = max(0, self.fade_alpha - self.fade_speed)
                fade_surf = pygame.Surface((Config.SCREEN_WIDTH, Config.SCREEN_HEIGHT), pygame.SRCALPHA)
                fade_surf.fill((0, 0, 0, self.fade_alpha))
                self.screen.blit(fade_surf, (0, 0))

            pygame.display.flip()
            self.clock.tick(Config.FPS)

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    # 运行游戏
    print("🚀 启动游戏中...")
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"❌ 游戏启动失败: {e}")
        import traceback
        traceback.print_exc()
        input("按回车退出...")
