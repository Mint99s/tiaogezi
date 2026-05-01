# -*- coding: utf-8 -*-
"""
Game Configuration and Constants
"""
import pygame

# Screen configuration
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
TITLE = "Q*Bert Cube Hopper"

# Color definitions (RGB)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
PINK = (255, 192, 203)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
LIGHT_GRAY = (192, 192, 192)
BROWN = (139, 69, 19)
DARK_BROWN = (101, 67, 33)

# Cube color stages (number of color changes needed per level)
# Level needs N jumps to finish where N = len(stage) - 1
COLOR_STAGES = [
    [BLUE, CYAN],                    # Level 1: 1 jump to finish
    [BLUE, CYAN, GREEN],             # Level 2: 2 jumps to finish
    [BLUE, CYAN, GREEN, YELLOW],     # Level 3: 3 jumps to finish
    [PURPLE, MAGENTA, PINK, ORANGE, RED],  # Level 4+: 4 jumps to finish
]

# Map configuration
CUBE_SIZE = 40
GRID_ROWS = 7
GRID_COLS = 7

# Player configuration
PLAYER_SPEED = 5
JUMP_DURATION = 15  # Animation frames for jump
STARTING_LIVES = 3

# Enemy configuration
ENEMY_SPEED = 3
BALL_SPEED = 4
ENEMY_SPAWN_INTERVAL = 300  # Frames

# Score configuration
SCORE_CUBE = 25      # Points for changing a cube color
SCORE_LEVEL = 1000    # Points for completing a level
SCORE_ENEMY = 500     # Points for defeating enemy (not used yet)
SCORE_DISC = 50       # Points for using a disc

# Level configuration
MAX_LEVEL = 99
DIFFICULTY_INCREASE = 2

# Font configuration
FONT_SIZE_SMALL = 20
FONT_SIZE_MEDIUM = 30
FONT_SIZE_LARGE = 48
