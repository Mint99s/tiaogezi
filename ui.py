# -*- coding: utf-8 -*-
"""
UI系统 - 生命值、计分、关卡显示
"""
import pygame
from config import *

class UI:
    """UI系统类"""
    
    def __init__(self):
        # 初始化字体
        try:
            # 尝试使用系统字体
            self.font_small = pygame.font.SysFont(None, FONT_SIZE_SMALL)
            self.font_medium = pygame.font.SysFont(None, FONT_SIZE_MEDIUM)
            self.font_large = pygame.font.SysFont(None, FONT_SIZE_LARGE)
        except:
            # 备用字体
            self.font_small = pygame.font.Font(None, FONT_SIZE_SMALL)
            self.font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
            self.font_large = pygame.font.Font(None, FONT_SIZE_LARGE)
    
    def draw_text(self, screen, text, x, y, color=WHITE, font=None, center=False):
        """绘制文本"""
        if font is None:
            font = self.font_medium
        
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        
        if center:
            text_rect.center = (x, y)
        else:
            text_rect.topleft = (x, y)
        
        screen.blit(text_surface, text_rect)
    
    def draw_lives(self, screen, lives, max_lives, assets, x=20, y=20):
        """绘制生命值"""
        # 绘制文字
        self.draw_text(screen, "LIVES:", x, y, YELLOW, self.font_small)
        
        # 绘制心形图标
        heart_x = x + 80
        heart_y = y
        
        for i in range(max_lives):
            if i < lives:
                screen.blit(assets['heart'], (heart_x + i * 30, heart_y))
            else:
                screen.blit(assets['empty_heart'], (heart_x + i * 30, heart_y))
    
    def draw_score(self, screen, score, x=20, y=60):
        """绘制分数"""
        score_text = f"SCORE: {score:06d}"
        self.draw_text(screen, score_text, x, y, WHITE, self.font_medium)
    
    def draw_level(self, screen, level, x=20, y=100):
        """绘制关卡"""
        level_text = f"LEVEL: {level}"
        self.draw_text(screen, level_text, x, y, CYAN, self.font_medium)
    
    def draw_progress(self, screen, completed, total, x=20, y=140):
        """绘制进度条"""
        bar_width = 200
        bar_height = 20
        
        # 背景
        pygame.draw.rect(screen, DARK_GRAY, (x, y, bar_width, bar_height))
        
        # 进度
        if total > 0:
            progress = completed / total
            pygame.draw.rect(screen, GREEN, (x, y, int(bar_width * progress), bar_height))
        
        # 边框
        pygame.draw.rect(screen, WHITE, (x, y, bar_width, bar_height), 2)
        
        # 文字
        progress_text = f"{completed}/{total}"
        self.draw_text(screen, progress_text, x + bar_width + 10, y, WHITE, self.font_small)
    
    def draw_game_title(self, screen):
        """绘制游戏标题"""
        self.draw_text(screen, "Q*BERT", SCREEN_WIDTH // 2, 100, ORANGE, self.font_large, center=True)
        self.draw_text(screen, "跳格子", SCREEN_WIDTH // 2, 160, YELLOW, self.font_medium, center=True)
    
    def draw_start_menu(self, screen):
        """绘制开始菜单"""
        self.draw_game_title(screen)
        
        self.draw_text(screen, "按 空格键 开始游戏", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, 
                        WHITE, self.font_medium, center=True)
        
        # 控制说明
        self.draw_text(screen, "控制方式:", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80,
                        CYAN, self.font_small, center=True)
        self.draw_text(screen, "Q = 左上  |  W = 右上", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 110,
                        WHITE, self.font_small, center=True)
        self.draw_text(screen, "A = 左下  |  S = 右下", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 140,
                        WHITE, self.font_small, center=True)
        self.draw_text(screen, "或使用 方向键组合", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 170,
                        GRAY, self.font_small, center=True)
    
    def draw_pause_menu(self, screen):
        """绘制暂停菜单"""
        # 半透明背景
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        screen.blit(overlay, (0, 0))
        
        self.draw_text(screen, "PAUSED", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50,
                        YELLOW, self.font_large, center=True)
        self.draw_text(screen, "按 P 继续", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20,
                        WHITE, self.font_medium, center=True)
        self.draw_text(screen, "按 ESC 退出", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70,
                        GRAY, self.font_medium, center=True)
    
    def draw_game_over(self, screen, score, level):
        """绘制游戏结束画面"""
        # 半透明背景
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        self.draw_text(screen, "GAME OVER", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80,
                        RED, self.font_large, center=True)
        
        self.draw_text(screen, f"最终分数: {score}", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2,
                        WHITE, self.font_medium, center=True)
        self.draw_text(screen, f"到达关卡: {level}", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40,
                        CYAN, self.font_medium, center=True)
        
        self.draw_text(screen, "按 空格键 重新开始", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 120,
                        YELLOW, self.font_medium, center=True)
        self.draw_text(screen, "按 ESC 退出", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 160,
                        GRAY, self.font_small, center=True)
    
    def draw_level_complete(self, screen, level, score_bonus):
        """绘制关卡完成画面"""
        # 半透明背景
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        screen.blit(overlay, (0, 0))
        
        self.draw_text(screen, f"LEVEL {level} COMPLETE!", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50,
                        GREEN, self.font_large, center=True)
        self.draw_text(screen, f"+{score_bonus} 分", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20,
                        YELLOW, self.font_medium, center=True)
        self.draw_text(screen, "准备进入下一关...", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80,
                        WHITE, self.font_small, center=True)
    
    def draw_controls_hint(self, screen, y=540):
        """绘制控制提示"""
        hint_text = "Q/W/A/S 移动  |  P 暂停  |  ESC 退出"
        self.draw_text(screen, hint_text, SCREEN_WIDTH // 2, y,
                        GRAY, self.font_small, center=True)
