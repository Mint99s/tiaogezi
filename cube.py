# -*- coding: utf-8 -*-
"""
等距立方体地图和方块类
"""
import pygame
from config import *

class Cube:
    """单个立方体方块类"""
    
    def __init__(self, row, col, color_stage_index=0):
        self.row = row
        self.col = col
        self.color_stage_index = color_stage_index
        self.current_color_index = 0
        self.is_complete = False
        
        # 获取颜色阶段
        if color_stage_index < len(COLOR_STAGES):
            self.colors = COLOR_STAGES[color_stage_index]
        else:
            self.colors = COLOR_STAGES[-1]
        
        # 计算等距屏幕位置
        self.calculate_screen_position()
        
    def calculate_screen_position(self):
        """计算等距投影的屏幕位置"""
        # 等距投影公式
        iso_x = (self.row - self.col) * (CUBE_SIZE // 2)
        iso_y = (self.row + self.col) * (CUBE_SIZE // 4)
        
        # 居中偏移
        self.screen_x = SCREEN_WIDTH // 2 + iso_x - CUBE_SIZE // 2
        self.screen_y = SCREEN_HEIGHT // 3 + iso_y
    
    def get_top_position(self):
        """获取立方体顶部位置（用于角色站立）"""
        return (self.screen_x + CUBE_SIZE // 2, self.screen_y)
    
    def change_color(self):
        """改变立方体颜色（玩家跳跃到方块时调用）"""
        if not self.is_complete:
            if self.current_color_index < len(self.colors) - 1:
                self.current_color_index += 1
                if self.current_color_index == len(self.colors) - 1:
                    self.is_complete = True
                return True
        return False
    
    def reset_color(self):
        """重置颜色（敌人碰到时）"""
        self.current_color_index = 0
        self.is_complete = False
    
    def get_current_color(self):
        """获取当前颜色"""
        return self.colors[self.current_color_index]
    
    def update(self, dt):
        """更新方块状态"""
        pass
    
    def draw(self, screen, assets):
        """绘制立方体"""
        color = self.get_current_color()
        if color in assets['cubes']:
            screen.blit(assets['cubes'][color], (self.screen_x, self.screen_y))


class Grid:
    """等距立方体格网地图类"""
    
    def __init__(self, level=1):
        self.level = level
        self.rows = min(4 + (level // 2), GRID_ROWS)
        self.cols = self.rows
        
        # 颜色阶段索引（根据关卡增加）
        self.color_stage_index = min((level - 1) // 2, len(COLOR_STAGES) - 1)
        
        self.cubes = {}
        self.create_grid()
        
    def create_grid(self):
        """创建三角形格网（Q*bert风格的金字塔）"""
        self.cubes = {}
        
        # Q*bert风格的金字塔：第一行1个，第二行2个，...，第n行n个
        for row in range(self.rows):
            for col in range(row + 1):
                cube = Cube(row, col, self.color_stage_index)
                self.cubes[(row, col)] = cube
    
    def get_cube(self, row, col):
        """获取指定位置的立方体"""
        return self.cubes.get((row, col))
    
    def has_cube(self, row, col):
        """检查指定位置是否有立方体"""
        return (row, col) in self.cubes
    
    def get_adjacent_cubes(self, row, col):
        """获取相邻的立方体（用于跳跃）"""
        adjacent = []
        
        # Q*bert风格：从(row, col)可以跳到：
        # (row+1, col) - 左下
        # (row+1, col+1) - 右下
        # (row-1, col-1) - 左上
        # (row-1, col) - 右上
        
        directions = [
            (1, 0),   # 左下
            (1, 1),   # 右下
            (-1, -1), # 左上
            (-1, 0),  # 右上
        ]
        
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if self.has_cube(new_row, new_col):
                adjacent.append((new_row, new_col, dr, dc))
        
        return adjacent
    
    def is_complete(self):
        """检查所有方块是否都已完成染色"""
        return all(cube.is_complete for cube in self.cubes.values())
    
    def get_progress(self):
        """获取完成进度"""
        completed = sum(1 for cube in self.cubes.values() if cube.is_complete)
        total = len(self.cubes)
        return completed, total
    
    def reset(self):
        """重置所有方块"""
        for cube in self.cubes.values():
            cube.current_color_index = 0
            cube.is_complete = False
    
    def update(self, dt):
        """更新所有方块"""
        for cube in self.cubes.values():
            cube.update(dt)
    
    def draw(self, screen, assets):
        """绘制所有立方体（按从后到前顺序）"""
        # 按row+col排序，确保正确的遮挡顺序
        sorted_cubes = sorted(self.cubes.values(), key=lambda c: c.row + c.col)
        for cube in sorted_cubes:
            cube.draw(screen, assets)
