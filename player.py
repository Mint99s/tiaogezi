# -*- coding: utf-8 -*-
"""
玩家角色类和跳跃逻辑
"""
import pygame
from config import *
import math

class Player:
    """玩家角色类"""
    
    def __init__(self, grid):
        self.grid = grid
        self.reset_position()
        
        # 跳跃状态
        self.is_jumping = False
        self.jump_progress = 0
        self.jump_duration = JUMP_DURATION
        self.jump_start_pos = (0, 0)
        self.jump_end_pos = (0, 0)
        self.target_row = 0
        self.target_col = 0
        self.jump_direction = (0, 0)
        
        # 位置偏移（用于绘制）
        self.offset_x = 0
        self.offset_y = 0
        
    def reset_position(self):
        """重置到起始位置（金字塔顶部）"""
        self.row = 0
        self.col = 0
        self.is_jumping = False
        self.jump_progress = 0
        self.update_screen_position()
    
    def update_screen_position(self):
        """更新屏幕位置"""
        if self.grid.has_cube(self.row, self.col):
            cube = self.grid.get_cube(self.row, self.col)
            self.screen_x = cube.screen_x + CUBE_SIZE // 2
            self.screen_y = cube.screen_y - 10  # 稍微在立方体上方
        else:
            self.screen_x = SCREEN_WIDTH // 2
            self.screen_y = SCREEN_HEIGHT // 3
    
    def can_jump(self, direction):
        """检查是否可以向指定方向跳跃"""
        if self.is_jumping:
            return False
        
        # 方向映射：(row增量, col增量)
        # Q*bert控制：
        # 左上 -> row-1, col-1 (如果col > 0)
        # 右上 -> row-1, col
        # 左下 -> row+1, col
        # 右下 -> row+1, col+1
        
        new_row, new_col = self.row + direction[0], self.col + direction[1]
        
        # 检查边界
        if new_row < 0 or new_col < 0:
            return False
        
        # 检查目标位置是否有立方体
        return self.grid.has_cube(new_row, new_col)
    
    def start_jump(self, direction):
        """开始跳跃动画"""
        if not self.can_jump(direction):
            return False
        
        self.is_jumping = True
        self.jump_progress = 0
        self.jump_direction = direction
        
        # 记录起始位置
        self.jump_start_pos = (self.screen_x, self.screen_y)
        
        # 计算目标位置
        self.target_row = self.row + direction[0]
        self.target_col = self.col + direction[1]
        
        target_cube = self.grid.get_cube(self.target_row, self.target_col)
        self.jump_end_pos = (
            target_cube.screen_x + CUBE_SIZE // 2,
            target_cube.screen_y - 10
        )
        
        return True
    
    def handle_input(self, keys):
        """处理输入"""
        if self.is_jumping:
            return
        
        # Q*bert风格控制
        # 方向键映射：
        # 左上方：W 或 上左（简化为 上+左 或单独的键）
        # 右上方：E 或 上右
        # 左下方：S 或 下左
        # 右下方：D 或 下右
        
        # 使用以下映射：
        # W/Up-Left -> (-1, -1) 左上
        # E/Up-Right -> (-1, 0) 右上
        # S/Down-Left -> (1, 0) 左下
        # D/Down-Right -> (1, 1) 右下
        
        # 或者更简单：方向键 + 组合
        # 左上：Q 或 上+左
        # 右上：W 或 上+右
        # 左下：A 或 下+左
        # 右下：S 或 下+右
        
        direction = None
        
        # WASD 风格
        if keys[pygame.K_q]:
            direction = (-1, -1)  # 左上
        elif keys[pygame.K_w]:
            direction = (-1, 0)   # 右上
        elif keys[pygame.K_a]:
            direction = (1, 0)    # 左下
        elif keys[pygame.K_s]:
            direction = (1, 1)    # 右下
        
        # 方向键组合
        elif keys[pygame.K_UP] and keys[pygame.K_LEFT]:
            direction = (-1, -1)
        elif keys[pygame.K_UP] and keys[pygame.K_RIGHT]:
            direction = (-1, 0)
        elif keys[pygame.K_DOWN] and keys[pygame.K_LEFT]:
            direction = (1, 0)
        elif keys[pygame.K_DOWN] and keys[pygame.K_RIGHT]:
            direction = (1, 1)
        
        if direction:
            self.start_jump(direction)
    
    def update(self, dt):
        """更新玩家状态"""
        if self.is_jumping:
            self.jump_progress += 1
            
            # 计算跳跃进度（0到1）
            t = self.jump_progress / self.jump_duration
            
            if t >= 1.0:
                # 跳跃完成
                self.finish_jump()
            else:
                # 抛物线运动
                # x: 线性插值
                # y: 抛物线（加上升）
                start_x, start_y = self.jump_start_pos
                end_x, end_y = self.jump_end_pos
                
                # 线性插值
                self.screen_x = start_x + (end_x - start_x) * t
                
                # 抛物线跳跃（向上凸起）
                jump_height = 30
                parabola = 4 * jump_height * t * (1 - t)
                self.screen_y = start_y + (end_y - start_y) * t - parabola
    
    def finish_jump(self):
        """完成跳跃"""
        self.is_jumping = False
        self.jump_progress = 0
        
        # 更新网格位置
        self.row = self.target_row
        self.col = self.target_col
        
        # 更新屏幕位置
        self.update_screen_position()
        
        # 改变方块颜色
        cube = self.grid.get_cube(self.row, self.col)
        if cube:
            color_changed = cube.change_color()
            return color_changed
        
        return False
    
    def fall(self):
        """玩家掉落"""
        pass
    
    def get_position(self):
        """获取当前位置"""
        return (self.row, self.col)
    
    def get_screen_position(self):
        """获取屏幕位置"""
        return (self.screen_x, self.screen_y)
    
    def draw(self, screen, assets):
        """绘制玩家"""
        player_surf = assets['player_jump'] if self.is_jumping else assets['player']
        
        # 居中绘制
        rect = player_surf.get_rect()
        rect.centerx = int(self.screen_x)
        rect.centery = int(self.screen_y)
        
        screen.blit(player_surf, rect)
