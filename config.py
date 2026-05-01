# -*- coding: utf-8 -*-
"""
游戏配置和常量定义
"""
import pygame

# 屏幕配置
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
TITLE = "Q*Bert 跳格子"

# 颜色定义 (RGB)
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

# 立方体颜色阶段 (每关需要的颜色切换次数)
COLOR_STAGES = [
    [BLUE, CYAN],  # 第1关：1次点击变蓝，再变青
    [BLUE, CYAN, GREEN],  # 第2关：2次点击
    [BLUE, CYAN, GREEN, YELLOW],  # 第3关：3次点击
    [PURPLE, MAGENTA, PINK, ORANGE, RED],  # 第4关+：4次点击
]

# 地图配置
CUBE_SIZE = 40
GRID_ROWS = 7
GRID_COLS = 7

# 玩家配置
PLAYER_SPEED = 5
JUMP_DURATION = 15  # 跳跃动画帧数
STARTING_LIVES = 3

# 敌人配置
ENEMY_SPEED = 3
BALL_SPEED = 4
ENEMY_SPAWN_INTERVAL = 300  # 帧数

# 计分配置
SCORE_CUBE = 25  # 改变一个方块的分数
SCORE_LEVEL = 1000  # 完成一关的分数
SCORE_ENEMY = 500  # 击败敌人的分数
SCORE_DISC = 50  # 使用传送盘的分数

# 关卡配置
MAX_LEVEL = 99
DIFFICULTY_INCREASE = 2  # 每增加的难度等级

# 字体配置
FONT_SIZE_SMALL = 20
FONT_SIZE_MEDIUM = 30
FONT_SIZE_LARGE = 48
