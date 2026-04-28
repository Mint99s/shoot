# -*- coding: utf-8 -*-
"""怪物类"""

import pygame
import math
import os
import sys
import random

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.config import (
    WIDTH, HEIGHT, ENEMY_BASE_SPEED, ENEMY_BASE_HEALTH,
    ENEMY_SIZE, WHITE, RED, GREEN, DARK_GRAY
)


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, enemy_type=1, wave_multiplier=1.0):
        super().__init__()
        
        self.x = x
        self.y = y
        self.enemy_type = enemy_type
        
        self._set_type_properties(wave_multiplier)
        
        self.width = ENEMY_SIZE + (enemy_type - 1) * 4
        self.height = ENEMY_SIZE + (enemy_type - 1) * 4
        
        self.vel_x = 0
        self.vel_y = 0
        
        self.original_image = None
        self.image = None
        self.rect = None
        self.mask = None
        
        self._load_image()
    
    def _set_type_properties(self, wave_multiplier):
        """根据怪物类型设置属性"""
        if self.enemy_type == 1:
            self.speed = ENEMY_BASE_SPEED * wave_multiplier
            self.health = ENEMY_BASE_HEALTH * wave_multiplier
            self.damage = 10
            self.score_value = 10
            self.drop_chance = 0.2
        elif self.enemy_type == 2:
            self.speed = ENEMY_BASE_SPEED * 0.8 * wave_multiplier
            self.health = ENEMY_BASE_HEALTH * 2 * wave_multiplier
            self.damage = 15
            self.score_value = 25
            self.drop_chance = 0.3
        elif self.enemy_type == 3:
            self.speed = ENEMY_BASE_SPEED * 0.6 * wave_multiplier
            self.health = ENEMY_BASE_HEALTH * 4 * wave_multiplier
            self.damage = 25
            self.score_value = 50
            self.drop_chance = 0.5
        
        self.max_health = self.health
    
    def _load_image(self):
        """加载怪物图像"""
        try:
            image_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
                                      'assets', 'images', f'enemy{self.enemy_type}.png')
            self.original_image = pygame.image.load(image_path).convert_alpha()
            self.original_image = pygame.transform.scale(self.original_image, (self.width, self.height))
        except:
            self.original_image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
            if self.enemy_type == 1:
                pygame.draw.ellipse(self.original_image, (50, 200, 50), (0, 0, self.width, self.height))
            elif self.enemy_type == 2:
                pygame.draw.rect(self.original_image, (220, 220, 220), (0, 0, self.width, self.height))
            else:
                pygame.draw.rect(self.original_image, (180, 30, 30), (0, 0, self.width, self.height))
        
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()
        self.rect.center = (self.x, self.y)
        self.mask = pygame.mask.from_surface(self.image)
    
    def update(self, player_pos):
        """更新怪物状态"""
        self._move_towards_player(player_pos)
        self.rect.center = (self.x, self.y)
    
    def _move_towards_player(self, player_pos):
        """朝玩家移动"""
        dx = player_pos[0] - self.x
        dy = player_pos[1] - self.y
        distance = math.sqrt(dx * dx + dy * dy)
        
        if distance > 0:
            self.vel_x = (dx / distance) * self.speed
            self.vel_y = (dy / distance) * self.speed
        
        self.x += self.vel_x
        self.y += self.vel_y
        
        self.x = max(self.width // 2, min(WIDTH - self.width // 2, self.x))
        self.y = max(self.height // 2, min(HEIGHT - self.height // 2, self.y))
    
    def take_damage(self, amount):
        """受到伤害"""
        self.health -= amount
        return self.health <= 0
    
    def should_drop_item(self):
        """判断是否掉落道具"""
        return random.random() < self.drop_chance
    
    def draw(self, screen):
        """绘制怪物"""
        screen.blit(self.image, self.rect)
        self._draw_health_bar(screen)
    
    def _draw_health_bar(self, screen):
        """绘制血条"""
        bar_width = self.width + 10
        bar_height = 4
        bar_x = self.x - bar_width // 2
        bar_y = self.y - self.height // 2 - 12
        
        health_ratio = self.health / self.max_health
        pygame.draw.rect(screen, DARK_GRAY, (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(screen, GREEN if health_ratio > 0.3 else RED,
                        (bar_x, bar_y, bar_width * health_ratio, bar_height))
        pygame.draw.rect(screen, WHITE, (bar_x, bar_y, bar_width, bar_height), 1)
    
    def get_position(self):
        """获取位置"""
        return (self.x, self.y)
    
    def get_rect(self):
        """获取碰撞矩形"""
        return self.rect
    
    def get_mask(self):
        """获取碰撞遮罩"""
        return self.mask
    
    @staticmethod
    def spawn_at_edge(wave_multiplier=1.0):
        """在屏幕边缘生成怪物"""
        enemy_type = random.choices([1, 2, 3], weights=[0.6, 0.3, 0.1])[0]
        
        side = random.choice(['top', 'bottom', 'left', 'right'])
        
        if side == 'top':
            x = random.randint(0, WIDTH)
            y = -ENEMY_SIZE
        elif side == 'bottom':
            x = random.randint(0, WIDTH)
            y = HEIGHT + ENEMY_SIZE
        elif side == 'left':
            x = -ENEMY_SIZE
            y = random.randint(0, HEIGHT)
        else:
            x = WIDTH + ENEMY_SIZE
            y = random.randint(0, HEIGHT)
        
        return Enemy(x, y, enemy_type, wave_multiplier)
