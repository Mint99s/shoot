# -*- coding: utf-8 -*-
"""子弹类"""

import pygame
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.config import (
    WIDTH, HEIGHT, BULLET_SPEED, BULLET_DAMAGE, BULLET_SIZE
)


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, angle, damage_multiplier=1.0):
        super().__init__()
        
        self.x = x
        self.y = y
        self.angle = angle
        self.speed = BULLET_SPEED
        self.base_damage = BULLET_DAMAGE
        self.damage = int(self.base_damage * damage_multiplier)
        self.size = BULLET_SIZE
        
        self.vel_x = 0
        self.vel_y = 0
        
        self.original_image = None
        self.image = None
        self.rect = None
        self.mask = None
        
        self._calculate_velocity()
        self._load_image()
    
    def _calculate_velocity(self):
        """计算子弹速度"""
        angle_rad = math.radians(self.angle)
        self.vel_x = math.cos(angle_rad) * self.speed
        self.vel_y = -math.sin(angle_rad) * self.speed
    
    def _load_image(self):
        """加载子弹图像"""
        try:
            image_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
                                      'assets', 'images', 'bullet.png')
            self.original_image = pygame.image.load(image_path).convert_alpha()
            self.original_image = pygame.transform.scale(self.original_image, (self.size, self.size))
        except:
            self.original_image = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
            pygame.draw.ellipse(self.original_image, (255, 215, 0), (0, 0, self.size, self.size))
        
        old_center = (self.x, self.y)
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        self.rect = self.image.get_rect()
        self.rect.center = old_center
        self.mask = pygame.mask.from_surface(self.image)
    
    def update(self):
        """更新子弹位置"""
        self.x += self.vel_x
        self.y += self.vel_y
        self.rect.center = (self.x, self.y)
        
        if self._is_off_screen():
            self.kill()
    
    def _is_off_screen(self):
        """检查是否超出屏幕"""
        return (self.x < -self.size or self.x > WIDTH + self.size or
                self.y < -self.size or self.y > HEIGHT + self.size)
    
    def get_damage(self):
        """获取伤害值"""
        return self.damage
    
    def get_rect(self):
        """获取碰撞矩形"""
        return self.rect
    
    def get_mask(self):
        """获取碰撞遮罩"""
        return self.mask
