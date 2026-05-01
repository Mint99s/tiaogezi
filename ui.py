# -*- coding: utf-8 -*-
"""
UI System - Health, Score, Level Display
All text in English to avoid encoding issues
"""
import pygame
from config import *

class UI:
    """UI System Class"""
    
    def __init__(self):
        # Initialize fonts using pygame default font
        self.font_small = pygame.font.Font(None, FONT_SIZE_SMALL)
        self.font_medium = pygame.font.Font(None, FONT_SIZE_MEDIUM)
        self.font_large = pygame.font.Font(None, FONT_SIZE_LARGE)
    
    def draw_text(self, screen, text, x, y, color=WHITE, font=None, center=False):
        """Draw text"""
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
        """Draw lives"""
        self.draw_text(screen, "LIVES:", x, y, YELLOW, self.font_small)
        
        heart_x = x + 80
        heart_y = y
        
        for i in range(max_lives):
            if i < lives:
                screen.blit(assets['heart'], (heart_x + i * 30, heart_y))
            else:
                screen.blit(assets['empty_heart'], (heart_x + i * 30, heart_y))
    
    def draw_score(self, screen, score, x=20, y=60):
        """Draw score"""
        score_text = f"SCORE: {score:06d}"
        self.draw_text(screen, score_text, x, y, WHITE, self.font_medium)
    
    def draw_level(self, screen, level, x=20, y=100):
        """Draw level"""
        level_text = f"LEVEL: {level}"
        self.draw_text(screen, level_text, x, y, CYAN, self.font_medium)
    
    def draw_progress(self, screen, completed, total, x=20, y=140):
        """Draw progress bar"""
        bar_width = 200
        bar_height = 20
        
        pygame.draw.rect(screen, DARK_GRAY, (x, y, bar_width, bar_height))
        
        if total > 0:
            progress = completed / total
            pygame.draw.rect(screen, GREEN, (x, y, int(bar_width * progress), bar_height))
        
        pygame.draw.rect(screen, WHITE, (x, y, bar_width, bar_height), 2)
        
        progress_text = f"{completed}/{total}"
        self.draw_text(screen, progress_text, x + bar_width + 10, y, WHITE, self.font_small)
    
    def draw_game_title(self, screen):
        """Draw game title"""
        self.draw_text(screen, "Q*BERT", SCREEN_WIDTH // 2, 100, ORANGE, self.font_large, center=True)
        self.draw_text(screen, "Cube Hopper", SCREEN_WIDTH // 2, 160, YELLOW, self.font_medium, center=True)
    
    def draw_start_menu(self, screen):
        """Draw start menu"""
        self.draw_game_title(screen)
        
        self.draw_text(screen, "Press SPACE to Start", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2, 
                        WHITE, self.font_medium, center=True)
        
        self.draw_text(screen, "Controls:", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80,
                        CYAN, self.font_small, center=True)
        self.draw_text(screen, "Q = Up-Left  |  W = Up-Right", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 110,
                        WHITE, self.font_small, center=True)
        self.draw_text(screen, "A = Down-Left  |  S = Down-Right", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 140,
                        WHITE, self.font_small, center=True)
        self.draw_text(screen, "or Arrow Key Combinations", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 170,
                        GRAY, self.font_small, center=True)
    
    def draw_pause_menu(self, screen):
        """Draw pause menu"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        screen.blit(overlay, (0, 0))
        
        self.draw_text(screen, "PAUSED", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50,
                        YELLOW, self.font_large, center=True)
        self.draw_text(screen, "Press P to Resume", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20,
                        WHITE, self.font_medium, center=True)
        self.draw_text(screen, "Press ESC to Quit", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70,
                        GRAY, self.font_medium, center=True)
    
    def draw_game_over(self, screen, score, level):
        """Draw game over screen"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        self.draw_text(screen, "GAME OVER", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80,
                        RED, self.font_large, center=True)
        
        self.draw_text(screen, f"Final Score: {score}", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2,
                        WHITE, self.font_medium, center=True)
        self.draw_text(screen, f"Level Reached: {level}", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40,
                        CYAN, self.font_medium, center=True)
        
        self.draw_text(screen, "Press SPACE to Restart", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 120,
                        YELLOW, self.font_medium, center=True)
        self.draw_text(screen, "Press ESC to Quit", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 160,
                        GRAY, self.font_small, center=True)
    
    def draw_level_complete(self, screen, level, score_bonus):
        """Draw level complete screen"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        screen.blit(overlay, (0, 0))
        
        self.draw_text(screen, f"LEVEL {level} COMPLETE!", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50,
                        GREEN, self.font_large, center=True)
        self.draw_text(screen, f"+{score_bonus} Points", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20,
                        YELLOW, self.font_medium, center=True)
        self.draw_text(screen, "Get Ready for Next Level...", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80,
                        WHITE, self.font_small, center=True)
    
    def draw_controls_hint(self, screen, y=540):
        """Draw controls hint"""
        hint_text = "Q/W/A/S to Move  |  P to Pause  |  ESC to Quit"
        self.draw_text(screen, hint_text, SCREEN_WIDTH // 2, y,
                        GRAY, self.font_small, center=True)
