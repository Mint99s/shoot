# -*- coding: utf-8 -*-
"""游戏素材生成脚本 - 使用PIL生成像素风格游戏素材"""

import os
from PIL import Image, ImageDraw, ImageFont

# 确保目录存在
os.makedirs('assets/images', exist_ok=True)

def create_pixel_player(size=32):
    """生成玩家像素角色"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 像素玩家 - 士兵风格
    # 头部
    draw.rectangle([8, 0, 23, 11], fill=(70, 130, 180))  # 头盔
    draw.rectangle([10, 4, 21, 10], fill=(255, 220, 180))  # 脸
    draw.rectangle([12, 5, 14, 7], fill=(0, 0, 0))  # 左眼
    draw.rectangle([17, 5, 19, 7], fill=(0, 0, 0))  # 右眼
    
    # 身体
    draw.rectangle([8, 12, 23, 24], fill=(50, 100, 150))  # 身体
    draw.rectangle([12, 14, 18, 20], fill=(100, 150, 200))  # 护甲
    
    # 武器
    draw.rectangle([24, 14, 30, 16], fill=(100, 100, 100))  # 枪身
    draw.rectangle([28, 13, 31, 17], fill=(80, 80, 80))  # 枪口
    
    # 腿
    draw.rectangle([10, 25, 14, 31], fill=(40, 80, 120))  # 左腿
    draw.rectangle([17, 25, 21, 31], fill=(40, 80, 120))  # 右腿
    
    img.save('assets/images/player.png')
    return img

def create_pixel_enemy(size=28, enemy_type=1):
    """生成怪物像素角色"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    if enemy_type == 1:
        # 基础怪物 - 绿色史莱姆
        draw.ellipse([2, 8, 25, 26], fill=(50, 200, 50))  # 身体
        draw.ellipse([4, 10, 23, 24], fill=(70, 220, 70))  # 高光
        draw.rectangle([8, 14, 12, 18], fill=(0, 0, 0))  # 左眼
        draw.rectangle([15, 14, 19, 18], fill=(0, 0, 0))  # 右眼
        draw.rectangle([11, 20, 16, 22], fill=(200, 50, 50))  # 嘴
    elif enemy_type == 2:
        # 中型怪物 - 骷髅
        draw.rectangle([6, 0, 21, 14], fill=(220, 220, 220))  # 头骨
        draw.rectangle([8, 4, 12, 8], fill=(0, 0, 0))  # 左眼窝
        draw.rectangle([15, 4, 19, 8], fill=(0, 0, 0))  # 右眼窝
        draw.rectangle([10, 10, 17, 12], fill=(0, 0, 0))  # 嘴
        draw.rectangle([10, 15, 17, 24], fill=(200, 200, 200))  # 脊柱
        draw.rectangle([6, 18, 21, 20], fill=(180, 180, 180))  # 肋骨
        draw.rectangle([10, 25, 12, 27], fill=(200, 200, 200))  # 左腿
        draw.rectangle([15, 25, 17, 27], fill=(200, 200, 200))  # 右腿
    elif enemy_type == 3:
        # 大型怪物 - 恶魔
        draw.rectangle([4, 6, 23, 24], fill=(180, 30, 30))  # 身体
        draw.rectangle([6, 0, 21, 8], fill=(180, 30, 30))  # 头
        draw.rectangle([2, 0, 6, 6], fill=(100, 100, 100))  # 左角
        draw.rectangle([21, 0, 25, 6], fill=(100, 100, 100))  # 右角
        draw.rectangle([8, 2, 12, 5], fill=(255, 255, 0))  # 左眼
        draw.rectangle([15, 2, 19, 5], fill=(255, 255, 0))  # 右眼
        draw.rectangle([10, 8, 17, 10], fill=(0, 0, 0))  # 嘴
        draw.rectangle([0, 10, 3, 18], fill=(180, 30, 30))  # 左臂
        draw.rectangle([24, 10, 27, 18], fill=(180, 30, 30))  # 右臂
    
    filename = f'assets/images/enemy{enemy_type}.png'
    img.save(filename)
    return img

def create_bullet(size=8):
    """生成子弹"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 金色子弹
    draw.ellipse([0, 0, size-1, size-1], fill=(255, 215, 0))
    draw.ellipse([1, 1, size-2, size-2], fill=(255, 255, 100))
    
    img.save('assets/images/bullet.png')
    return img

def create_health_item(size=20):
    """生成生命恢复道具"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 红色心形
    draw.rectangle([6, 2, 13, 10], fill=(255, 50, 50))
    draw.rectangle([2, 6, 17, 14], fill=(255, 50, 50))
    draw.rectangle([6, 10, 13, 17], fill=(255, 50, 50))
    draw.rectangle([10, 14, 10, 17], fill=(255, 50, 50))
    
    # 高光
    draw.rectangle([6, 4, 8, 6], fill=(255, 150, 150))
    
    img.save('assets/images/health.png')
    return img

def create_speed_item(size=20):
    """生成速度提升道具"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 蓝色闪电
    draw.rectangle([10, 0, 14, 4], fill=(50, 150, 255))
    draw.rectangle([8, 4, 14, 8], fill=(50, 150, 255))
    draw.rectangle([6, 8, 14, 12], fill=(50, 150, 255))
    draw.rectangle([8, 12, 14, 16], fill=(50, 150, 255))
    draw.rectangle([10, 16, 12, 20], fill=(50, 150, 255))
    
    # 高光
    draw.rectangle([10, 4, 12, 8], fill=(100, 200, 255))
    
    img.save('assets/images/speed.png')
    return img

def create_damage_item(size=20):
    """生成伤害提升道具"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 橙色星星
    draw.rectangle([8, 0, 11, 6], fill=(255, 150, 0))
    draw.rectangle([4, 6, 15, 9], fill=(255, 150, 0))
    draw.rectangle([0, 9, 19, 12], fill=(255, 150, 0))
    draw.rectangle([4, 12, 15, 15], fill=(255, 150, 0))
    draw.rectangle([6, 15, 13, 17], fill=(255, 150, 0))
    draw.rectangle([8, 17, 11, 20], fill=(255, 150, 0))
    
    # 高光
    draw.rectangle([8, 8, 11, 10], fill=(255, 200, 50))
    
    img.save('assets/images/damage.png')
    return img

def create_background(width=1200, height=800):
    """生成地图背景"""
    img = Image.new('RGBA', (width, height), (40, 40, 50))
    draw = ImageDraw.Draw(img)
    
    # 网格地面
    tile_size = 40
    for x in range(0, width, tile_size):
        for y in range(0, height, tile_size):
            # 交替颜色
            if (x // tile_size + y // tile_size) % 2 == 0:
                color = (45, 45, 55)
            else:
                color = (40, 40, 50)
            draw.rectangle([x, y, x + tile_size, y + tile_size], fill=color)
    
    # 添加一些装饰性的地板纹理
    for _ in range(50):
        import random
        x = random.randint(0, width)
        y = random.randint(0, height)
        s = random.randint(2, 8)
        draw.rectangle([x, y, x + s, y + s], fill=(35, 35, 45))
    
    img.save('assets/images/background.png')
    return img

def create_weapon(size=24):
    """生成武器图片"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 手枪
    draw.rectangle([4, 8, 16, 14], fill=(80, 80, 80))  # 枪身
    draw.rectangle([16, 6, 22, 10], fill=(60, 60, 60))  # 枪管
    draw.rectangle([4, 14, 8, 20], fill=(139, 69, 19))  # 握把
    draw.rectangle([10, 14, 14, 18], fill=(50, 50, 50))  # 扳机
    
    img.save('assets/images/weapon.png')
    return img

def create_game_over_overlay(width=1200, height=800):
    """生成游戏结束遮罩（用于参考）"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 180))
    draw = ImageDraw.Draw(img)
    
    # 边框
    draw.rectangle([width//4 - 2, height//4 - 2, 3*width//4 + 2, 3*height//4 + 2], fill=(200, 0, 0))
    draw.rectangle([width//4, height//4, 3*width//4, 3*height//4], fill=(50, 50, 60))
    
    img.save('assets/images/gameover_overlay.png')
    return img

def main():
    print("开始生成游戏素材...")
    
    # 生成玩家
    print("生成玩家角色...")
    create_pixel_player()
    
    # 生成怪物
    print("生成怪物...")
    for i in range(1, 4):
        create_pixel_enemy(enemy_type=i)
    
    # 生成子弹
    print("生成子弹...")
    create_bullet()
    
    # 生成道具
    print("生成道具...")
    create_health_item()
    create_speed_item()
    create_damage_item()
    
    # 生成武器
    print("生成武器...")
    create_weapon()
    
    # 生成背景
    print("生成背景地图...")
    create_background()
    
    # 生成游戏结束遮罩
    print("生成游戏结束遮罩...")
    create_game_over_overlay()
    
    print("\n所有素材生成完成！")
    print(f"素材保存位置: {os.path.abspath('assets/images')}")

if __name__ == '__main__':
    main()
