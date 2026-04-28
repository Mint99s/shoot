# -*- coding: utf-8 -*-
"""道具类"""

import pygame
import os
import sys
import random
import math

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.config import (
    ITEM_SIZE, ITEM_DURATION
)


class Item(pygame.sprite.Sprite):
    HEALTH = 'health'
    SPEED = 'speed'
    DAMAGE = 'damage'
    
    ITEM_TYPES = [HEALTH, SPEED, DAMAGE]
    
    def __init__(self, x, y, item_type=None):
        super().__init__()
        
        self.x = x
        self.y = y
        
        if item_type is None:
            self.item_type = random.choice(self.ITEM_TYPES)
        else:
            self.item_type = item_type
        
        self.size = ITEM_SIZE
        self.lifetime = ITEM_DURATION
        self.spawn_time = pygame.time.get_ticks()
        
        self._set_item_properties()
        
        self.original_image = None
        self.image = None
        self.rect = None
        self.mask = None
        
        self.bob_offset = 0
        self.bob_speed = 0.05
        self.bob_amplitude = 3
        
        self._load_image()
    
    def _set_item_properties(self):
        """设置道具属性"""
        if self.item_type == self.HEALTH:
            self.heal_amount = 30
            self.name = "生命恢复"
        elif self.item_type == self.SPEED:
            self.speed_multiplier = 1.5
            self.duration = 5000
            self.name = "速度提升"
        elif self.item_type == self.DAMAGE:
            self.damage_multiplier = 2.0
            self.duration = 5000
            self.name = "伤害提升"
    
    def _load_image(self):
        """加载道具图像"""
        image_file = f'{self.item_type}.png'
        
        try:
            image_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
                                      'assets', 'images', image_file)
            self.original_image = pygame.image.load(image_path).convert_alpha()
            self.original_image = pygame.transform.scale(self.original_image, (self.size, self.size))
        except:
            self.original_image = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
            if self.item_type == self.HEALTH:
                pygame.draw.rect(self.original_image, (255, 50, 50), (4, 4, 12, 12))
            elif self.item_type == self.SPEED:
                pygame.draw.rect(self.original_image, (50, 150, 255), (4, 4, 12, 12))
            else:
                pygame.draw.rect(self.original_image, (255, 150, 0), (4, 4, 12, 12))
        
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()
        self.rect.center = (self.x, self.y)
        self.mask = pygame.mask.from_surface(self.image)
    
    def update(self):
        """更新道具状态"""
        self.bob_offset += self.bob_speed
        bob_y = self.y + math.sin(self.bob_offset) * self.bob_amplitude
        
        self.rect.center = (self.x, int(bob_y))
        
        current_time = pygame.time.get_ticks()
        if current_time - self.spawn_time > self.lifetime:
            self.kill()
    
    def apply_effect(self, player):
        """应用道具效果到玩家"""
        if self.item_type == self.HEALTH:
            player.heal(self.heal_amount)
        elif self.item_type == self.SPEED:
            player.apply_speed_boost(self.speed_multiplier, self.duration)
        elif self.item_type == self.DAMAGE:
            player.apply_damage_boost(self.damage_multiplier, self.duration)
        
        self.kill()
    
    def get_rect(self):
        """获取碰撞矩形"""
        return self.rect
    
    def get_mask(self):
        """获取碰撞遮罩"""
        return self.mask
    
    def draw(self, screen):
        """绘制道具"""
        screen.blit(self.image, self.rect)
    
    def get_type(self):
        """获取道具类型"""
        return self.item_type
