# -*- coding: utf-8 -*-
"""
敌人AI和弹跳球逻辑
"""
import pygame
import random
from config import *

class BaseEnemy:
    """敌人基类"""
    
    def __init__(self, grid, row=0, col=0):
        self.grid = grid
        self.row = row
        self.col = col
        
        # 跳跃状态
        self.is_jumping = False
        self.jump_progress = 0
        self.jump_duration = JUMP_DURATION + 5
        self.jump_start_pos = (0, 0)
        self.jump_end_pos = (0, 0)
        self.target_row = 0
        self.target_col = 0
        
        # 移动计时器
        self.move_timer = 0
        self.move_interval = 60  # 帧数
        
        # 活动状态
        self.active = True
        
        self.update_screen_position()
    
    def update_screen_position(self):
        """更新屏幕位置"""
        if self.grid.has_cube(self.row, self.col):
            cube = self.grid.get_cube(self.row, self.col)
            self.screen_x = cube.screen_x + CUBE_SIZE // 2
            self.screen_y = cube.screen_y - 10
        else:
            self.screen_x = 0
            self.screen_y = 0
    
    def get_possible_moves(self):
        """获取可能的移动方向"""
        moves = []
        
        # 敌人通常只能向下移动
        # 左下 (1, 0) 和 右下 (1, 1)
        directions = [(1, 0), (1, 1)]
        
        for dr, dc in directions:
            new_row, new_col = self.row + dr, self.col + dc
            if self.grid.has_cube(new_row, new_col):
                moves.append((dr, dc))
        
        return moves
    
    def choose_move(self):
        """选择移动方向（由子类实现）"""
        moves = self.get_possible_moves()
        if moves:
            return random.choice(moves)
        return None
    
    def start_jump(self, direction):
        """开始跳跃"""
        if self.is_jumping:
            return
        
        self.is_jumping = True
        self.jump_progress = 0
        
        self.jump_start_pos = (self.screen_x, self.screen_y)
        
        self.target_row = self.row + direction[0]
        self.target_col = self.col + direction[1]
        
        if self.grid.has_cube(self.target_row, self.target_col):
            target_cube = self.grid.get_cube(self.target_row, self.target_col)
            self.jump_end_pos = (
                target_cube.screen_x + CUBE_SIZE // 2,
                target_cube.screen_y - 10
            )
    
    def update(self, dt):
        """更新敌人状态"""
        if not self.active:
            return
        
        if self.is_jumping:
            self.jump_progress += 1
            t = self.jump_progress / self.jump_duration
            
            if t >= 1.0:
                self.finish_jump()
            else:
                start_x, start_y = self.jump_start_pos
                end_x, end_y = self.jump_end_pos
                
                self.screen_x = start_x + (end_x - start_x) * t
                
                jump_height = 25
                parabola = 4 * jump_height * t * (1 - t)
                self.screen_y = start_y + (end_y - start_y) * t - parabola
        else:
            # 等待移动
            self.move_timer += 1
            if self.move_timer >= self.move_interval:
                self.move_timer = 0
                direction = self.choose_move()
                if direction:
                    self.start_jump(direction)
                else:
                    # 无法移动，从地图底部掉落
                    self.active = False
    
    def finish_jump(self):
        """完成跳跃"""
        self.is_jumping = False
        self.jump_progress = 0
        self.row = self.target_row
        self.col = self.target_col
        self.update_screen_position()
    
    def get_position(self):
        """获取当前位置"""
        return (self.row, self.col)
    
    def get_screen_position(self):
        """获取屏幕位置"""
        return (self.screen_x, self.screen_y)
    
    def draw(self, screen, assets):
        """绘制敌人（由子类实现）"""
        pass


class CoilyEnemy(BaseEnemy):
    """Coily风格敌人 - 追踪玩家"""
    
    def __init__(self, grid, player, row=0, col=0):
        super().__init__(grid, row, col)
        self.player = player
        self.move_interval = 45  # 比普通敌人快
    
    def choose_move(self):
        """追踪玩家的移动选择"""
        moves = self.get_possible_moves()
        if not moves:
            return None
        
        player_row, player_col = self.player.get_position()
        
        # 选择最接近玩家的方向
        best_move = None
        best_distance = float('inf')
        
        for dr, dc in moves:
            new_row = self.row + dr
            new_col = self.col + dc
            
            # 计算与玩家的距离
            distance = abs(new_row - player_row) + abs(new_col - player_col)
            
            if distance < best_distance:
                best_distance = distance
                best_move = (dr, dc)
        
        return best_move if best_move else random.choice(moves)
    
    def draw(self, screen, assets):
        """绘制Coily敌人"""
        if not self.active:
            return
        
        enemy_surf = assets['enemy']
        rect = enemy_surf.get_rect()
        rect.centerx = int(self.screen_x)
        rect.centery = int(self.screen_y)
        screen.blit(enemy_surf, rect)


class BouncingBall(BaseEnemy):
    """弹跳球 - Slick/Ugg风格"""
    
    def __init__(self, grid, ball_type='green', row=0, col=0):
        super().__init__(grid, row, col)
        self.ball_type = ball_type
        self.move_interval = 50
        
        # 决定从哪里开始（顶部的随机位置）
        if row == 0 and col == 0:
            # 从顶部边缘随机选择
            self.row = 0
            # 可以从顶部的任意位置开始
            top_cols = [0]  # 简化：从顶部开始
            self.col = random.choice(top_cols)
        
        self.update_screen_position()
    
    def get_possible_moves(self):
        """获取可能的移动方向（只能向下）"""
        moves = []
        # 弹跳球只能向下方移动
        directions = [(1, 0), (1, 1)]
        
        for dr, dc in directions:
            new_row, new_col = self.row + dr, self.col + dc
            if self.grid.has_cube(new_row, new_col):
                moves.append((dr, dc))
        
        return moves
    
    def finish_jump(self):
        """完成跳跃 - 绿色球会改变方块颜色"""
        super().finish_jump()
        
        # 绿色球(Slick)会将方块恢复为初始颜色
        if self.ball_type == 'green':
            cube = self.grid.get_cube(self.row, self.col)
            if cube:
                cube.reset_color()
    
    def draw(self, screen, assets):
        """绘制弹跳球"""
        if not self.active:
            return
        
        if self.ball_type == 'green':
            ball_surf = assets['green_ball']
        else:
            ball_surf = assets['red_ball']
        
        rect = ball_surf.get_rect()
        rect.centerx = int(self.screen_x)
        rect.centery = int(self.screen_y)
        screen.blit(ball_surf, rect)


class EnemyManager:
    """敌人管理器"""
    
    def __init__(self, grid, player):
        self.grid = grid
        self.player = player
        self.enemies = []
        
        # 生成计时器
        self.spawn_timer = 0
        self.spawn_interval = ENEMY_SPAWN_INTERVAL
        
        # 难度设置
        self.difficulty = 1
        
    def set_difficulty(self, level):
        """根据关卡设置难度"""
        self.difficulty = min(level, 10)
        self.spawn_interval = max(120, ENEMY_SPAWN_INTERVAL - (level - 1) * 20)
    
    def spawn_enemy(self):
        """生成敌人"""
        if len(self.enemies) >= 3 + self.difficulty:
            return
        
        # 随机选择敌人类
        enemy_types = ['ball', 'ball', 'coily']  # 球更常见
        enemy_type = random.choice(enemy_types)
        
        # 从顶部开始位置
        start_row = 0
        start_col = 0
        
        if enemy_type == 'coily':
            enemy = CoilyEnemy(self.grid, self.player, start_row, start_col)
        else:
            ball_type = 'green' if random.random() > 0.5 else 'red'
            enemy = BouncingBall(self.grid, ball_type, start_row, start_col)
        
        self.enemies.append(enemy)
    
    def update(self, dt):
        """更新所有敌人"""
        # 生成计时器
        self.spawn_timer += 1
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_timer = 0
            self.spawn_enemy()
        
        # 更新敌人
        for enemy in self.enemies[:]:
            enemy.update(dt)
            
            # 移除不活跃的敌人
            if not enemy.active:
                self.enemies.remove(enemy)
            
            # 检查与玩家的碰撞
            if enemy.active and not enemy.is_jumping and not self.player.is_jumping:
                enemy_pos = enemy.get_position()
                player_pos = self.player.get_position()
                
                if enemy_pos == player_pos:
                    # 碰撞！
                    return True
        
        return False
    
    def check_collision(self, row, col):
        """检查指定位置是否有敌人"""
        for enemy in self.enemies:
            if enemy.active and enemy.get_position() == (row, col):
                return True
        return False
    
    def clear_enemies(self):
        """清除所有敌人"""
        self.enemies = []
        self.spawn_timer = 0
    
    def draw(self, screen, assets):
        """绘制所有敌人"""
        for enemy in self.enemies:
            enemy.draw(screen, assets)
