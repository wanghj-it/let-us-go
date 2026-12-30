#!/usr/bin/env python3
"""
《孤岛遗产》游戏启动器
"""

import os
import sys
import subprocess
import time


def setup_game():
    """设置游戏环境"""
    print("🎮 《孤岛遗产》游戏启动器")
    print("=" * 50)

    # 1. 检查Python版本
    if sys.version_info < (3, 7):
        print("❌ 需要 Python 3.7 或更高版本")
        print("   当前版本:", sys.version)
        return False

    # 2. 检查依赖
    print("📦 检查依赖...")
    try:
        import pygame
        print("✅ 所有依赖已安装")
    except ImportError as e:
        print(f"❌ 缺少依赖: {e}")
        print("   请运行: pip install -r requirements.txt")
        return False

    # 3. 检查文件
    print("\n📁 检查文件...")
    required_files = ['game.py', 'config.py', 'story_data.py', 'utils.py']
    missing_files = []

    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} 不存在")
            missing_files.append(file)

    if missing_files:
        print(f"\n⚠️  缺少 {len(missing_files)} 个必要文件")
        return False

    # 4. 检查资源
    print("\n🖼️ 检查资源...")
    if not os.path.exists('assets'):
        print("⚠️ assets目录不存在，创建中...")
        os.makedirs('assets/characters', exist_ok=True)
        os.makedirs('assets/backgrounds', exist_ok=True)
        os.makedirs('assets/ui', exist_ok=True)
        os.makedirs('assets/sounds', exist_ok=True)

    # 5. 检查角色图片
    characters_dir = 'assets/characters'
    if os.path.exists(characters_dir):
        character_files = [f for f in os.listdir(characters_dir)
                           if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        print(f"✅ 找到 {len(character_files)} 个角色图片")
    else:
        print("❌ 角色图片目录不存在")

    print("\n" + "=" * 50)
    print("✅ 所有检查完成！")
    return True


def start_game():
    """启动游戏"""
    print("\n🚀 启动《孤岛遗产》...")
    print("-" * 50)
    print("控制说明：")
    print("  鼠标点击  - 选择选项")
    print("  数字键1-9 - 快速选择")
    print("  空格键    - 跳过对话")
    print("  ESC       - 打开菜单")
    print("  I         - 物品栏")
    print("  Ctrl+S    - 快速保存")
    print("  Ctrl+L    - 快速读取")
    print("-" * 50)
    print("按任意键开始游戏...")
    input()

    # 启动游戏
    try:
        import game
        print("✅ 游戏模块加载成功")

        game_instance = game.Game()
        print("✅ 游戏实例创建成功")
        game_instance.run()

    except Exception as e:
        print(f"❌ 游戏启动失败: {e}")
        print("按任意键退出...")
        input()
        return False

    return True


def main():
    """主函数"""
    if setup_game():
        start_game()
    else:
        print("\n❌ 游戏无法启动，请检查以上错误")
        print("按任意键退出...")
        input()
        sys.exit(1)


if __name__ == "__main__":
    main()
