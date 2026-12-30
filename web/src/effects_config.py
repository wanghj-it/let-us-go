"""节点表现配置：震动、闪白、雾、视频、音效。

与剧情数据分开存放，剧情节点本身不带表现字段。
键是剧情节点编号；未列出的节点只用默认淡入。
"""

# 屏幕震动：强度(px) 与持续(ms)
SHAKE = {
    "night_ritual": {"power": 6, "duration": 800},
    "dagger_vision": {"power": 18, "duration": 1400},
    "coast_attack": {"power": 14, "duration": 900},
    "chase_sequence": {"power": 10, "duration": 1200},
    "showdown_1": {"power": 8, "duration": 700},
    "showdown_hit": {"power": 5, "duration": 500},
    "all_confess": {"power": 7, "duration": 900},
    "greed_curse": {"power": 16, "duration": 1500},
}

# 闪白 / 闪色：颜色与持续(ms)
FLASH = {
    "dagger_vision": {"color": "#7ff5e0", "duration": 700},
    "coast_attack": {"color": "#ffffff", "duration": 350},
    "ghost_forgiveness": {"color": "#fff3c4", "duration": 1200},
}

# 节点进入时的视频：文件、是否循环、是否压暗
VIDEO = {
    "night_ritual": {"file": "夜祭仪式.mp4", "loop": True, "dim": 0.25},
    "dagger_vision": {"file": "诅咒幻象.mp4", "loop": True, "dim": 0.15},
    "ghost_forgiveness": {"file": "亡魂安息.mp4", "loop": False, "dim": 0.1},
    "justice_ending": {"file": "真相大白.mp4", "loop": False, "dim": 0.1},
}

# 立绘入场抖动（表现人物惊惧）
CHAR_SHAKE = {
    "dagger_vision": True,
    "coast_attack": True,
    "all_confess": True,
    "showdown_hit": True,
}

# 雾效：浓度 0-1，作用于背景之上、立绘之下
FOG = {
    "start": 0.9,
    "explore_intro": 0.5,
    "explore_hub": 0.7,
    "coast_attack": 0.6,
    "coast_help": 0.5,
    "coast_back": 0.6,
    "coast_talk": 0.7,
    "coast_protect": 0.6,
    "cave_hub": 0.5,
    "cave_notes": 0.4,
    "cave_map": 0.4,
    "treasure_trip": 0.8,
    "treasure_chamber": 0.4,
    "greed_curse": 1.0,
    "peaceful_retirement": 0.6,
}

# 镜头缓推（Ken Burns）：起始缩放与结束缩放
ZOOM = {
    "start": {"from": 1.0, "to": 1.08},
    "coast_attack": {"from": 1.0, "to": 1.08},
    "night_ritual": {"from": 1.0, "to": 1.12},
    "dagger_vision": {"from": 1.05, "to": 1.18},
    "showdown_1": {"from": 1.1, "to": 1.0},
    "all_confess": {"from": 1.0, "to": 1.1},
    "treasure_chamber": {"from": 1.0, "to": 1.1},
    "ghost_forgiveness": {"from": 1.05, "to": 1.0},
    "justice_ending": {"from": 1.0, "to": 1.06},
    "greed_curse": {"from": 1.0, "to": 1.14},
}

# 氛围音乐：按情绪分组，每组一个合成配方
# 键是 BGM 名（story.json 里节点 music 字段的文件名）
MUSIC_MOOD = {
    "bgm_mystery": "dark",
    "bgm_ancient": "dark",
    "bgm_suspense": "dark",
    "bgm_investigation": "calm",
    "bgm_science": "calm",
    "bgm_discovery": "calm",
    "bgm_reveal": "calm",
    "bgm_ritual": "ritual",
    "bgm_ritual_intense": "ritual",
    "bgm_vision": "ritual",
    "bgm_ghost": "ritual",
    "bgm_danger": "danger",
    "bgm_final": "danger",
    "bgm_sad": "sad",
    "bgm_ending_medium": "sad",
    "bgm_ending_bad": "danger",
    "bgm_ending_good": "bright",
    "bgm_ending_hidden": "bright",
    "bgm_tension": "tension",
    "bgm_confession": "solemn",
    "bgm_hope": "hope",
}

# 节点表现用：剧情数据里每个节点均已自带 music，这里留空。
NODE_MUSIC = {}

# 选择音效映射到合成配方
SOUND_RECIPE = {
    "sfx_choice": "tick",
    "sfx_page": "page",
    "sfx_item_get": "chime",
    "sfx_coin": "coin",
    "sfx_dagger": "blade",
    "sfx_alert": "alert",
    "sfx_chase": "step",
    "sfx_accuse": "gavel",
    "sfx_record": "hiss",
}

CONFIG = {
    "shake": SHAKE,
    "flash": FLASH,
    "video": VIDEO,
    "charShake": CHAR_SHAKE,
    "fog": FOG,
    "zoom": ZOOM,
    "musicMood": MUSIC_MOOD,
    "nodeMusic": NODE_MUSIC,
    "soundRecipe": SOUND_RECIPE,
}
