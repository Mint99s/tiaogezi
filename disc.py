# -*- coding: utf-8 -*-
"""
传送盘系统
"""
import pygame
import random
from config import *

class Disc:
    """传送盘类"""
    
    def __init__(self, side, grid):
        self.side = side  # 'left' 或 'right'
        self.grid = grid
        self.active = True
        self.used = False
        
        # 动画参数
        self.float_offset = 0
        self.float_speed = 0.05
        
        # 计算位置
        self.calculate_position()
    
    def calculate_position(self):
        """计算传送盘的屏幕位置"""
        # 获取地图的边界立方体
        max_row = max(cube.row for cube in self.grid.cubes.values()) if self.grid.cubes else 0
        
        # 传送盘在地图边缘的半空中
        if self.side == 'left':
            # 左侧传送盘 - 指向左上角
            # 选择一个中间位置的行
            disc_row = max_row // 2
            disc_col = 0
            
            # 获取参考立方体位置
            ref_cube = self.grid.get_cube(disc_row, disc_col)
            if ref_cube:
                self.screen_x = ref_cube.screen_x - 80
                self.screen_y = ref_cube.screen_y - 40
            else:
                self.screen_x = SCREEN_WIDTH // 2 - 150
                self.screen_y = SCREEN_HEIGHT // 2
        else:
            # 右侧传送盘 - 指向右上角
            disc_row = max_row // 2
            disc_col = disc_row  # 最右侧
            
            ref_cube = self.grid.get_cube(disc_row, disc_col)
            if ref_cube:
                self.screen_x = ref_cube.screen_x + CUBE_SIZE + 40
                self.screen_y = ref_cube.screen_y - 40
            else:
                self.screen_x = SCREEN_WIDTH // 2 + 100
                self.screen_y = SCREEN_HEIGHT // 2
    
    def can_use(self, player_row, player_col):
        """检查玩家是否可以使用这个传送盘"""
        if not self.active or self.used:
            return False
        
        # 玩家必须在边缘位置
        max_row = max(cube.row for cube in self.grid.cubes.values()) if self.grid.cubes else 0
        
        if self.side == 'left':
            # 左侧传送盘：玩家在最左列 (col=0) 且不在顶部
            return player_col == 0 and player_row > 0
        else:
            # 右侧传送盘：玩家在最右列 (col = row)
            return player_col == player_row and player_row > 0
    
    def get_destination(self):
        """获取传送目的地（顶部）"""
        return (0, 0)
    
    def use(self):
        """使用传送盘"""
        self.used = True
        self.active = False
    
    def reset(self):
        """重置传送盘"""
        self.used = False
        self.active = True
    
    def update(self, dt):
        """更新传送盘动画"""
        self.float_offset = (self.float_offset + self.float_speed) % (2 * 3.14159)
    
    def get_draw_position(self):
        """获取绘制位置（带浮动效果）"""
        float_y = self.screen_y + 5 * (self.float_offset % (2 * 3.14159) / 3.14159 - 1)
        return (self.screen_x, float_y)
    
    def draw(self, screen, assets):
        """绘制传送盘"""
        if not self.active:
            return
        
        disc_surf = assets['disc']
        x, y = self.get_draw_position()
        
        rect = disc_surf.get_rect()
        rect.centerx = int(x)
        rect.centery = int(y)
        
        # 发光效果
        screen.blit(assets['disc_glow'], rect, special_flags=pygame.BLEND_RGB_ADD)
        screen.blit(disc_surf, rect)


class DiscManager:
    """传送盘管理器"""
    
    def __init__(self, grid):
        self.grid = grid
        self.discs = []
        self.create_discs()
    
    def create_discs(self):
        """创建传送盘"""
        self.discs = [
            Disc('left', self.grid),
            Disc('right', self.grid)
        ]
    
    def check_disc_use(self, player, direction):
        """检查玩家是否尝试使用传送盘"""
        player_row, player_col = player.get_position()
        
        # 检查是否有传送盘可用
        for disc in self.discs:
            if disc.can_use(player_row, player_col):
                # 检查方向是否正确
                if disc.side == 'left' and direction == (-1, -1):
                    # 玩家想向左上跳，但那里没有方块
                    if not self.grid.has_cube(player_row - 1, player_col - 1):
                        return disc
                elif disc.side == 'right' and direction == (-1, 0):
                    # 玩家想向右上跳，但那里没有方块
                    if not self.grid.has_cube(player_row - 1, player_col):
                        return disc
        
        return None
    
    def use_disc(self, disc):
        """使用传送盘"""
        disc.use()
        return disc.get_destination()
    
    def reset_discs(self):
        """重置所有传送盘"""
        for disc in self.discs:
            disc.reset()
    
    def update(self, dt):
        """更新所有传送盘"""
        for disc in self.discs:
            disc.update(dt)
    
    def draw(self, screen, assets):
        """绘制所有传送盘"""
        for disc in self.discs:
            disc.draw(screen, assets)
