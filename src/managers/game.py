# -*- coding: utf-8 -*-
"""游戏管理类"""

import pygame
import os
import sys
import random

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.config import (
    WIDTH, HEIGHT, FPS, TITLE,
    WHITE, BLACK, RED, GREEN, BLUE, YELLOW, GRAY, DARK_GRAY,
    ENEMY_SPAWN_INTERVAL, WAVE_BASE_ENEMIES, WAVE_ENEMY_INCREMENT, WAVE_DELAY
)
from src.entities.player import Player
from src.entities.enemy import Enemy
from src.entities.bullet import Bullet
from src.entities.item import Item


class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_over = False
        self.paused = False
        
        try:
            font_path = pygame.font.match_font('simhei')
            if font_path:
                self.font_large = pygame.font.Font(font_path, 64)
                self.font_medium = pygame.font.Font(font_path, 36)
                self.font_small = pygame.font.Font(font_path, 24)
            else:
                self.font_large = pygame.font.SysFont('arial', 64)
                self.font_medium = pygame.font.SysFont('arial', 36)
                self.font_small = pygame.font.SysFont('arial', 24)
        except:
            self.font_large = pygame.font.SysFont('arial', 64)
            self.font_medium = pygame.font.SysFont('arial', 36)
            self.font_small = pygame.font.SysFont('arial', 24)
        
        self._load_assets()
        self._init_game()
    
    def _load_assets(self):
        """加载游戏资源"""
        try:
            bg_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
                                   'assets', 'images', 'background.png')
            self.background = pygame.image.load(bg_path).convert()
        except:
            self.background = pygame.Surface((WIDTH, HEIGHT))
            self.background.fill((40, 40, 50))
        
        try:
            wp_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
                                   'assets', 'images', 'weapon.png')
            self.weapon_image = pygame.image.load(wp_path).convert_alpha()
        except:
            self.weapon_image = None
    
    def _init_game(self):
        """初始化游戏状态"""
        self.player = Player(WIDTH // 2, HEIGHT // 2)
        
        self.enemies = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        self.items = pygame.sprite.Group()
        
        self.score = 0
        self.wave = 1
        self.enemies_killed = 0
        self.enemies_spawned = 0
        self.total_enemies_in_wave = WAVE_BASE_ENEMIES
        
        self.last_spawn_time = pygame.time.get_ticks()
        self.spawn_interval = ENEMY_SPAWN_INTERVAL
        self.wave_start_time = pygame.time.get_ticks()
        self.wave_delay_active = False
        
        self.game_over = False
        self.paused = False
        
        self.wave_announcement_text = None
        self.wave_announcement_timer = 0
        self._show_wave_announcement()
    
    def _show_wave_announcement(self):
        """显示波次提示"""
        self.wave_announcement_text = f"第 {self.wave} 波"
        self.wave_announcement_timer = 3000
    
    def _spawn_enemy(self):
        """生成敌人"""
        if self.wave_delay_active:
            return
        
        current_time = pygame.time.get_ticks()
        
        if self.enemies_spawned < self.total_enemies_in_wave:
            if current_time - self.last_spawn_time > self.spawn_interval:
                wave_multiplier = 1.0 + (self.wave - 1) * 0.15
                enemy = Enemy.spawn_at_edge(wave_multiplier)
                self.enemies.add(enemy)
                self.enemies_spawned += 1
                self.last_spawn_time = current_time
    
    def _check_wave_complete(self):
        """检查波次是否完成"""
        if (self.enemies_spawned >= self.total_enemies_in_wave and 
            len(self.enemies) == 0 and 
            not self.wave_delay_active):
            self._start_new_wave()
    
    def _start_new_wave(self):
        """开始新波次"""
        self.wave += 1
        self.enemies_spawned = 0
        self.total_enemies_in_wave = WAVE_BASE_ENEMIES + (self.wave - 1) * WAVE_ENEMY_INCREMENT
        
        self.spawn_interval = max(500, ENEMY_SPAWN_INTERVAL - (self.wave - 1) * 100)
        
        self.wave_delay_active = True
        self.wave_start_time = pygame.time.get_ticks()
        self._show_wave_announcement()
    
    def _update_wave_delay(self):
        """更新波次延迟"""
        if self.wave_delay_active:
            current_time = pygame.time.get_ticks()
            if current_time - self.wave_start_time > WAVE_DELAY:
                self.wave_delay_active = False
    
    def _handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.game_over:
                        self._init_game()
                    else:
                        self.paused = not self.paused
                
                elif event.key == pygame.K_r and self.game_over:
                    self._init_game()
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1 and not self.game_over and not self.paused:
                    self.player.shoot(self.bullets, Bullet)
    
    def _update(self):
        """更新游戏状态"""
        if self.game_over or self.paused:
            return
        
        dt = self.clock.get_time()
        keys_pressed = pygame.key.get_pressed()
        mouse_pos = pygame.mouse.get_pos()
        
        self.player.update(keys_pressed, mouse_pos, dt)
        
        self.bullets.update()
        
        player_pos = self.player.get_position()
        self.enemies.update(player_pos)
        
        self.items.update()
        
        self._spawn_enemy()
        self._update_wave_delay()
        self._check_wave_complete()
        
        self._check_collisions()
        
        if self.wave_announcement_timer > 0:
            self.wave_announcement_timer -= dt
    
    def _check_collisions(self):
        """检测碰撞"""
        hits = pygame.sprite.groupcollide(self.enemies, self.bullets, False, True, 
                                          pygame.sprite.collide_mask)
        
        for enemy, bullets_list in hits.items():
            for bullet in bullets_list:
                if enemy.take_damage(bullet.get_damage()):
                    self.score += enemy.score_value
                    self.enemies_killed += 1
                    
                    if enemy.should_drop_item():
                        item = Item(enemy.x, enemy.y)
                        self.items.add(item)
                    
                    enemy.kill()
        
        player_mask = self.player.get_mask()
        player_rect = self.player.get_rect()
        
        for enemy in self.enemies:
            if pygame.sprite.collide_mask(enemy, self.player):
                if self.player.take_damage(enemy.damage):
                    self.game_over = True
                
                enemy_rect = enemy.get_rect()
                dx = player_rect.centerx - enemy_rect.centerx
                dy = player_rect.centery - enemy_rect.centery
                distance = (dx ** 2 + dy ** 2) ** 0.5
                
                if distance > 0:
                    push_distance = 20
                    enemy.x -= (dx / distance) * push_distance
                    enemy.y -= (dy / distance) * push_distance
        
        for item in self.items:
            if pygame.sprite.collide_mask(item, self.player):
                item.apply_effect(self.player)
    
    def _draw(self):
        """绘制游戏画面"""
        self.screen.blit(self.background, (0, 0))
        
        for item in self.items:
            item.draw(self.screen)
        
        for bullet in self.bullets:
            self.screen.blit(bullet.image, bullet.rect)
        
        for enemy in self.enemies:
            enemy.draw(self.screen)
        
        self.player.draw(self.screen)
        
        self._draw_ui()
        
        if self.wave_announcement_timer > 0:
            self._draw_wave_announcement()
        
        if self.wave_delay_active and self.wave > 1:
            self._draw_wave_countdown()
        
        if self.paused:
            self._draw_pause_overlay()
        
        if self.game_over:
            self._draw_game_over()
        
        pygame.display.flip()
    
    def _draw_ui(self):
        """绘制UI界面"""
        health_text = self.font_small.render(f"生命: {self.player.health}/{self.player.max_health}", 
                                              True, WHITE)
        self.screen.blit(health_text, (20, 20))
        
        health_bar_width = 200
        health_bar_height = 20
        health_bar_x = 20
        health_bar_y = 50
        health_ratio = self.player.health / self.player.max_health
        
        pygame.draw.rect(self.screen, DARK_GRAY, 
                        (health_bar_x, health_bar_y, health_bar_width, health_bar_height))
        pygame.draw.rect(self.screen, GREEN if health_ratio > 0.3 else RED,
                        (health_bar_x, health_bar_y, health_bar_width * health_ratio, health_bar_height))
        pygame.draw.rect(self.screen, WHITE,
                        (health_bar_x, health_bar_y, health_bar_width, health_bar_height), 2)
        
        score_text = self.font_small.render(f"分数: {self.score}", True, YELLOW)
        self.screen.blit(score_text, (20, 85))
        
        wave_text = self.font_small.render(f"波次: {self.wave}", True, BLUE)
        self.screen.blit(wave_text, (20, 115))
        
        kills_text = self.font_small.render(f"击杀: {self.enemies_killed}", True, RED)
        self.screen.blit(kills_text, (20, 145))
        
        remaining_text = self.font_small.render(
            f"剩余敌人: {len(self.enemies)}/{self.total_enemies_in_wave - self.enemies_spawned + len(self.enemies)}",
            True, WHITE
        )
        self.screen.blit(remaining_text, (20, 175))
        
        self._draw_buffs()
    
    def _draw_buffs(self):
        """绘制增益效果提示"""
        y_offset = 220
        
        if self.player.speed_boost_timer > 0:
            speed_text = self.font_small.render(
                f"速度提升: {self.player.speed_boost_timer // 1000 + 1}s",
                True, BLUE
            )
            self.screen.blit(speed_text, (20, y_offset))
            y_offset += 30
        
        if self.player.damage_boost_timer > 0:
            damage_text = self.font_small.render(
                f"伤害提升: {self.player.damage_boost_timer // 1000 + 1}s",
                True, (255, 150, 0)
            )
            self.screen.blit(damage_text, (20, y_offset))
    
    def _draw_wave_announcement(self):
        """绘制波次提示"""
        alpha = min(255, int(self.wave_announcement_timer / 3000 * 255))
        
        text_surface = self.font_large.render(self.wave_announcement_text, True, WHITE)
        text_surface.set_alpha(alpha)
        
        text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50))
        self.screen.blit(text_surface, text_rect)
        
        sub_text = self.font_medium.render("准备战斗！", True, YELLOW)
        sub_text.set_alpha(alpha)
        sub_rect = sub_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20))
        self.screen.blit(sub_text, sub_rect)
    
    def _draw_wave_countdown(self):
        """绘制波次倒计时"""
        current_time = pygame.time.get_ticks()
        remaining = max(0, (WAVE_DELAY - (current_time - self.wave_start_time)) // 1000 + 1)
        
        countdown_text = self.font_medium.render(f"下一波: {remaining}秒", True, WHITE)
        text_rect = countdown_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 100))
        self.screen.blit(countdown_text, text_rect)
    
    def _draw_pause_overlay(self):
        """绘制暂停界面"""
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        pause_text = self.font_large.render("游戏暂停", True, WHITE)
        pause_rect = pause_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50))
        self.screen.blit(pause_text, pause_rect)
        
        resume_text = self.font_medium.render("按 ESC 继续", True, GRAY)
        resume_rect = resume_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20))
        self.screen.blit(resume_text, resume_rect)
    
    def _draw_game_over(self):
        """绘制游戏结束界面"""
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        box_width = 500
        box_height = 400
        box_x = (WIDTH - box_width) // 2
        box_y = (HEIGHT - box_height) // 2
        
        pygame.draw.rect(self.screen, (50, 50, 60), 
                        (box_x, box_y, box_width, box_height))
        pygame.draw.rect(self.screen, RED,
                        (box_x, box_y, box_width, box_height), 3)
        
        game_over_text = self.font_large.render("游戏结束", True, RED)
        game_over_rect = game_over_text.get_rect(center=(WIDTH // 2, box_y + 60))
        self.screen.blit(game_over_text, game_over_rect)
        
        score_text = self.font_medium.render(f"最终分数: {self.score}", True, YELLOW)
        score_rect = score_text.get_rect(center=(WIDTH // 2, box_y + 130))
        self.screen.blit(score_text, score_rect)
        
        wave_text = self.font_medium.render(f"到达波次: {self.wave}", True, BLUE)
        wave_rect = wave_text.get_rect(center=(WIDTH // 2, box_y + 180))
        self.screen.blit(wave_text, wave_rect)
        
        kills_text = self.font_medium.render(f"总击杀数: {self.enemies_killed}", True, GREEN)
        kills_rect = kills_text.get_rect(center=(WIDTH // 2, box_y + 230))
        self.screen.blit(kills_text, kills_rect)
        
        restart_text = self.font_small.render("按 R 重新开始", True, WHITE)
        restart_rect = restart_text.get_rect(center=(WIDTH // 2, box_y + 300))
        self.screen.blit(restart_text, restart_rect)
        
        quit_text = self.font_small.render("按 ESC 退出", True, GRAY)
        quit_rect = quit_text.get_rect(center=(WIDTH // 2, box_y + 340))
        self.screen.blit(quit_text, quit_rect)
    
    def run(self):
        """运行游戏主循环"""
        while self.running:
            self.clock.tick(FPS)
            self._handle_events()
            self._update()
            self._draw()
        
        pygame.quit()
        sys.exit()
