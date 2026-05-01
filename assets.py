# -*- coding: utf-8 -*-
"""
自动素材生成器
生成游戏所需的所有视觉素材：角色、立方体、敌人、UI等
"""
import pygame
from config import *

class AssetGenerator:
    def __init__(self):
        self.assets = {}
        
    def generate_all(self):
        """生成所有游戏素材"""
        self.generate_player()
        self.generate_cubes()
        self.generate_enemies()
        self.generate_discs()
        self.generate_ui_elements()
        return self.assets
    
    def draw_isometric_cube(self, surface, x, y, size, top_color, left_color, right_color):
        """绘制等距立方体"""
        # 顶面 (菱形)
        top_points = [
            (x + size // 2, y),
            (x + size, y + size // 4),
            (x + size // 2, y + size // 2),
            (x, y + size // 4)
        ]
        pygame.draw.polygon(surface, top_color, top_points)
        pygame.draw.polygon(surface, BLACK, top_points, 1)
        
        # 左面
        left_points = [
            (x, y + size // 4),
            (x + size // 2, y + size // 2),
            (x + size // 2, y + size),
            (x, y + size * 3 // 4)
        ]
        pygame.draw.polygon(surface, left_color, left_points)
        pygame.draw.polygon(surface, BLACK, left_points, 1)
        
        # 右面
        right_points = [
            (x + size // 2, y + size // 2),
            (x + size, y + size // 4),
            (x + size, y + size * 3 // 4),
            (x + size // 2, y + size)
        ]
        pygame.draw.polygon(surface, right_color, right_points)
        pygame.draw.polygon(surface, BLACK, right_points, 1)
    
    def generate_cubes(self):
        """生成各种颜色的立方体素材"""
        cube_assets = {}
        size = CUBE_SIZE
        
        for color_stage in COLOR_STAGES:
            for color in color_stage:
                # 创建表面
                surf = pygame.Surface((size + 2, size + 2), pygame.SRCALPHA)
                
                # 计算阴影颜色
                r, g, b = color
                dark_color = (max(0, r - 60), max(0, g - 60), max(0, b - 60))
                light_color = (min(255, r + 30), min(255, g + 30), min(255, b + 30))
                
                self.draw_isometric_cube(surf, 1, 1, size, light_color, dark_color, color)
                
                cube_assets[color] = surf
        
        self.assets['cubes'] = cube_assets
    
    def generate_player(self):
        """生成玩家角色素材"""
        size = 32
        surf = pygame.Surface((size, size), pygame.SRCALPHA)
        
        # 绘制Q*bert风格的角色（橙色圆形身体，大眼睛）
        # 身体
        pygame.draw.ellipse(surf, ORANGE, (4, 8, 24, 20))
        pygame.draw.ellipse(surf, DARK_BROWN, (4, 8, 24, 20), 2)
        
        # 眼睛
        pygame.draw.circle(surf, WHITE, (10, 14), 5)
        pygame.draw.circle(surf, WHITE, (22, 14), 5)
        pygame.draw.circle(surf, BLACK, (11, 14), 3)
        pygame.draw.circle(surf, BLACK, (23, 14), 3)
        
        # 鼻子/嘴巴
        pygame.draw.ellipse(surf, RED, (12, 22, 8, 4))
        
        # 腿
        pygame.draw.line(surf, ORANGE, (8, 26), (4, 32), 3)
        pygame.draw.line(surf, ORANGE, (24, 26), (28, 32), 3)
        pygame.draw.line(surf, DARK_BROWN, (8, 26), (4, 32), 1)
        pygame.draw.line(surf, DARK_BROWN, (24, 26), (28, 32), 1)
        
        # 跳跃状态（稍微变化）
        jump_surf = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.ellipse(jump_surf, ORANGE, (4, 4, 24, 20))
        pygame.draw.ellipse(jump_surf, DARK_BROWN, (4, 4, 24, 20), 2)
        pygame.draw.circle(jump_surf, WHITE, (10, 10), 5)
        pygame.draw.circle(jump_surf, WHITE, (22, 10), 5)
        pygame.draw.circle(jump_surf, BLACK, (11, 10), 3)
        pygame.draw.circle(jump_surf, BLACK, (23, 10), 3)
        pygame.draw.ellipse(jump_surf, RED, (12, 18, 8, 4))
        pygame.draw.line(jump_surf, ORANGE, (8, 22), (2, 30), 3)
        pygame.draw.line(jump_surf, ORANGE, (24, 22), (30, 30), 3)
        pygame.draw.line(jump_surf, DARK_BROWN, (8, 22), (2, 30), 1)
        pygame.draw.line(jump_surf, DARK_BROWN, (24, 22), (30, 30), 1)
        
        self.assets['player'] = surf
        self.assets['player_jump'] = jump_surf
    
    def generate_enemies(self):
        """生成敌人素材"""
        size = 28
        
        # 紫色敌人 (Coily风格)
        enemy_surf = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.ellipse(enemy_surf, PURPLE, (2, 4, 24, 20))
        pygame.draw.ellipse(enemy_surf, MAGENTA, (2, 4, 24, 20), 2)
        pygame.draw.circle(enemy_surf, WHITE, (8, 10), 4)
        pygame.draw.circle(enemy_surf, WHITE, (20, 10), 4)
        pygame.draw.circle(enemy_surf, RED, (9, 10), 2)
        pygame.draw.circle(enemy_surf, RED, (21, 10), 2)
        pygame.draw.line(enemy_surf, PURPLE, (6, 22), (2, 28), 3)
        pygame.draw.line(enemy_surf, PURPLE, (22, 22), (26, 28), 3)
        
        # 弹跳球 (Slick风格 - 绿色)
        ball_surf = pygame.Surface((24, 24), pygame.SRCALPHA)
        pygame.draw.circle(ball_surf, GREEN, (12, 12), 10)
        pygame.draw.circle(ball_surf, DARK_GRAY, (12, 12), 10, 2)
        pygame.draw.circle(ball_surf, WHITE, (9, 9), 3)
        pygame.draw.circle(ball_surf, BLACK, (9, 9), 1)
        pygame.draw.circle(ball_surf, WHITE, (15, 9), 3)
        pygame.draw.circle(ball_surf, BLACK, (15, 9), 1)
        pygame.draw.ellipse(ball_surf, BLACK, (8, 15, 8, 4))
        
        # 红色球 (Ugg风格)
        red_ball_surf = pygame.Surface((24, 24), pygame.SRCALPHA)
        pygame.draw.circle(red_ball_surf, RED, (12, 12), 10)
        pygame.draw.circle(red_ball_surf, DARK_GRAY, (12, 12), 10, 2)
        pygame.draw.circle(red_ball_surf, WHITE, (9, 9), 3)
        pygame.draw.circle(red_ball_surf, BLACK, (9, 9), 1)
        pygame.draw.circle(red_ball_surf, WHITE, (15, 9), 3)
        pygame.draw.circle(red_ball_surf, BLACK, (15, 9), 1)
        pygame.draw.ellipse(red_ball_surf, BLACK, (8, 15, 8, 4))
        
        self.assets['enemy'] = enemy_surf
        self.assets['green_ball'] = ball_surf
        self.assets['red_ball'] = red_ball_surf
    
    def generate_discs(self):
        """生成传送盘素材"""
        size = 40
        disc_surf = pygame.Surface((size, size), pygame.SRCALPHA)
        
        # 飞碟形状
        pygame.draw.ellipse(disc_surf, YELLOW, (5, 15, 30, 10))
        pygame.draw.ellipse(disc_surf, ORANGE, (5, 15, 30, 10), 2)
        pygame.draw.ellipse(disc_surf, CYAN, (10, 10, 20, 12))
        pygame.draw.ellipse(disc_surf, BLUE, (10, 10, 20, 12), 1)
        
        # 闪烁效果
        glow_surf = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.ellipse(glow_surf, (*YELLOW, 128), (0, 10, 40, 20))
        
        self.assets['disc'] = disc_surf
        self.assets['disc_glow'] = glow_surf
    
    def generate_ui_elements(self):
        """生成UI元素素材"""
        # 生命值图标（心形）
        heart_size = 24
        heart_surf = pygame.Surface((heart_size, heart_size), pygame.SRCALPHA)
        pygame.draw.polygon(heart_surf, RED, [
            (12, 22),
            (2, 12),
            (2, 8),
            (6, 4),
            (12, 8),
            (18, 4),
            (22, 8),
            (22, 12)
        ])
        pygame.draw.polygon(heart_surf, DARK_GRAY, [
            (12, 22),
            (2, 12),
            (2, 8),
            (6, 4),
            (12, 8),
            (18, 4),
            (22, 8),
            (22, 12)
        ], 1)
        
        # 空心形
        empty_heart_surf = pygame.Surface((heart_size, heart_size), pygame.SRCALPHA)
        pygame.draw.polygon(empty_heart_surf, GRAY, [
            (12, 22),
            (2, 12),
            (2, 8),
            (6, 4),
            (12, 8),
            (18, 4),
            (22, 8),
            (22, 12)
        ], 2)
        
        self.assets['heart'] = heart_surf
        self.assets['empty_heart'] = empty_heart_surf
        
        # 星星图标（计分）
        star_size = 20
        star_surf = pygame.Surface((star_size, star_size), pygame.SRCALPHA)
        pygame.draw.polygon(star_surf, YELLOW, [
            (10, 2),
            (12, 8),
            (18, 8),
            (14, 12),
            (16, 18),
            (10, 15),
            (4, 18),
            (6, 12),
            (2, 8),
            (8, 8)
        ])
        
        self.assets['star'] = star_surf
