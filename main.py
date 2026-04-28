# -*- coding: utf-8 -*-
"""像素生存射击游戏 - 主程序入口"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.managers.game import Game


def main():
    """主函数"""
    print("=" * 50)
    print("像素生存射击游戏")
    print("=" * 50)
    print("\n操作说明:")
    print("  - WASD / 方向键: 移动")
    print("  - 鼠标移动: 瞄准")
    print("  - 鼠标左键: 射击")
    print("  - ESC: 暂停/继续")
    print("  - R (游戏结束时): 重新开始")
    print("\n道具说明:")
    print("  - 红色心形: 恢复生命")
    print("  - 蓝色闪电: 速度提升")
    print("  - 橙色星星: 伤害提升")
    print("=" * 50)
    print("\n游戏开始...\n")
    
    game = Game()
    game.run()


if __name__ == '__main__':
    main()
