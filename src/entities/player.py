# -*- coding: utf-8 -*-
"""玩家类"""

import pygame
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.config import (
    WIDTH, HEIGHT, PLAYER_SPEED, PLAYER_MAX_HEALTH,
    PLAYER_SIZE, WHITE, RED, GREEN, DARK_GRAY
)


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = PLAYER_SIZE
        self.height = PLAYER_SIZE
        self.health = PLAYER_MAX_HEALTH
        self.max_health = PLAYER_MAX_HEALTH
        self.speed = PLAYER_SPEED
        self.base_speed = PLAYER_SPEED
        self.damage_multiplier = 1.0
        self.angle = 0
        
        self.speed_boost_timer = 0
        self.damage_boost_timer = 0
        
        self.vel_x = 0
        self.vel_y = 0
        
        self.original_image = None
        self.image = None
        self.rect = None
        self.mask = None
        
        self._load_image()
    
    def _load_image(self):
        """加载玩家图像"""
        try:
            image_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
                                      'assets', 'images', 'player.png')
            self.original_image = pygame.image.load(image_path).convert_alpha()
            self.original_image = pygame.transform.scale(self.original_image, (self.width, self.height))
        except:
            self.original_image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
            pygame.draw.rect(self.original_image, (70, 130, 180), (0, 0, self.width, self.height))
            pygame.draw.rect(self.original_image, (255, 220, 180), (4, 0, 24, 12))
            pygame.draw.rect(self.original_image, (0, 0, 0), (8, 4, 4, 4))
            pygame.draw.rect(self.original_image, (0, 0, 0), (18, 4, 4, 4))
        
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()
        self.rect.center = (self.x, self.y)
        self.mask = pygame.mask.from_surface(self.image)
    
    def update(self, keys_pressed, mouse_pos, dt):
        """更新玩家状态"""
        self.vel_x = 0
        self.vel_y = 0
        
        if keys_pressed[pygame.K_w] or keys_pressed[pygame.K_UP]:
            self.vel_y = -self.speed
        if keys_pressed[pygame.K_s] or keys_pressed[pygame.K_DOWN]:
            self.vel_y = self.speed
        if keys_pressed[pygame.K_a] or keys_pressed[pygame.K_LEFT]:
            self.vel_x = -self.speed
        if keys_pressed[pygame.K_d] or keys_pressed[pygame.K_RIGHT]:
            self.vel_x = self.speed
        
        if self.vel_x != 0 and self.vel_y != 0:
            self.vel_x *= 0.707
            self.vel_y *= 0.707
        
        self.x += self.vel_x
        self.y += self.vel_y
        
        self.x = max(self.width // 2, min(WIDTH - self.width // 2, self.x))
        self.y = max(self.height // 2, min(HEIGHT - self.height // 2, self.y))
        
        self._update_angle(mouse_pos)
        self._update_boosts(dt)
        
        self.rect.center = (self.x, self.y)
    
    def _update_angle(self, mouse_pos):
        """更新朝向角度"""
        dx = mouse_pos[0] - self.x
        dy = mouse_pos[1] - self.y
        self.angle = math.degrees(math.atan2(-dy, dx))
        
        old_center = self.rect.center
        self.image = pygame.transform.rotate(self.original_image, self.angle)
        self.rect = self.image.get_rect()
        self.rect.center = old_center
        self.mask = pygame.mask.from_surface(self.image)
    
    def _update_boosts(self, dt):
        """更新增益效果"""
        if self.speed_boost_timer > 0:
            self.speed_boost_timer -= dt
            if self.speed_boost_timer <= 0:
                self.speed = self.base_speed
        
        if self.damage_boost_timer > 0:
            self.damage_boost_timer -= dt
            if self.damage_boost_timer <= 0:
                self.damage_multiplier = 1.0
    
    def shoot(self, bullet_group, bullet_class):
        """射击"""
        angle_rad = math.radians(self.angle)
        bullet_x = self.x + math.cos(angle_rad) * (self.width // 2 + 5)
        bullet_y = self.y - math.sin(angle_rad) * (self.height // 2 + 5)
        
        bullet = bullet_class(bullet_x, bullet_y, self.angle, self.damage_multiplier)
        bullet_group.add(bullet)
        return bullet
    
    def take_damage(self, amount):
        """受到伤害"""
        self.health -= amount
        return self.health <= 0
    
    def heal(self, amount):
        """恢复生命"""
        self.health = min(self.max_health, self.health + amount)
    
    def apply_speed_boost(self, multiplier, duration):
        """应用速度增益"""
        self.speed = self.base_speed * multiplier
        self.speed_boost_timer = duration
    
    def apply_damage_boost(self, multiplier, duration):
        """应用伤害增益"""
        self.damage_multiplier = multiplier
        self.damage_boost_timer = duration
    
    def draw(self, screen):
        """绘制玩家"""
        screen.blit(self.image, self.rect)
        self._draw_health_bar(screen)
    
    def _draw_health_bar(self, screen):
        """绘制血条"""
        bar_width = 40
        bar_height = 5
        bar_x = self.x - bar_width // 2
        bar_y = self.y - self.height // 2 - 15
        
        health_ratio = self.health / self.max_health
        pygame.draw.rect(screen, DARK_GRAY, 
                        (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(screen, GREEN if health_ratio > 0.3 else RED,
                        (bar_x, bar_y, bar_width * health_ratio, bar_height))
        pygame.draw.rect(screen, WHITE,
                        (bar_x, bar_y, bar_width, bar_height), 1)
    
    def get_position(self):
        """获取位置"""
        return (self.x, self.y)
    
    def get_rect(self):
        """获取碰撞矩形"""
        return self.rect
    
    def get_mask(self):
        """获取碰撞遮罩"""
        return self.mask
