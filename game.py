# -*- coding: utf-8 -*-
"""
游戏主循环和状态管理
"""
import pygame
import sys
from config import *
from cube import Grid
from player import Player
from enemy import EnemyManager
from disc import DiscManager
from ui import UI
from assets import AssetGenerator

class GameState:
    """游戏状态枚举"""
    MENU = 0
    PLAYING = 1
    PAUSED = 2
    GAME_OVER = 3
    LEVEL_COMPLETE = 4

class Game:
    """主游戏类"""
    
    def __init__(self):
        # 初始化Pygame显示
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        
        # 生成素材
        asset_generator = AssetGenerator()
        self.assets = asset_generator.generate_all()
        
        # 初始化UI
        self.ui = UI()
        
        # 游戏状态
        self.state = GameState.MENU
        
        # 游戏数据
        self.score = 0
        self.lives = STARTING_LIVES
        self.level = 1
        self.high_score = 0
        
        # 关卡完成计时器
        self.level_complete_timer = 0
        self.level_complete_duration = 120  # 帧数
        
        # 初始化游戏对象（初始时为None）
        self.grid = None
        self.player = None
        self.enemy_manager = None
        self.disc_manager = None
        
        # 玩家跳跃前的位置（用于检测掉落）
        self.player_jump_start = None
        
    def init_game(self):
        """初始化新游戏"""
        self.score = 0
        self.lives = STARTING_LIVES
        self.level = 1
        self.init_level()
    
    def init_level(self):
        """Initialize current level"""
        # Create grid
        self.grid = Grid(self.level)
        
        # Create player
        self.player = Player(self.grid)
        
        # Color the starting cube (player is already standing on it)
        start_cube = self.grid.get_cube(0, 0)
        if start_cube:
            start_cube.change_color()
            self.score += SCORE_CUBE
        
        # Create enemy manager
        self.enemy_manager = EnemyManager(self.grid, self.player)
        self.enemy_manager.set_difficulty(self.level)
        
        # Create disc manager
        self.disc_manager = DiscManager(self.grid)
        
        # Reset state
        self.state = GameState.PLAYING
    
    def next_level(self):
        """进入下一关"""
        self.level += 1
        # 关卡奖励
        self.score += SCORE_LEVEL
        self.init_level()
    
    def lose_life(self):
        """失去一条生命"""
        self.lives -= 1
        
        if self.lives <= 0:
            self.game_over()
        else:
            # 重置玩家和敌人位置
            self.player.reset_position()
            self.enemy_manager.clear_enemies()
            self.disc_manager.reset_discs()
    
    def game_over(self):
        """游戏结束"""
        self.state = GameState.GAME_OVER
        if self.score > self.high_score:
            self.high_score = self.score
    
    def handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            elif event.type == pygame.KEYDOWN:
                # 菜单状态
                if self.state == GameState.MENU:
                    if event.key == pygame.K_SPACE:
                        self.init_game()
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()
                
                # 游戏中状态
                elif self.state == GameState.PLAYING:
                    if event.key == pygame.K_p:
                        self.state = GameState.PAUSED
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()
                
                # 暂停状态
                elif self.state == GameState.PAUSED:
                    if event.key == pygame.K_p:
                        self.state = GameState.PLAYING
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()
                
                # 游戏结束状态
                elif self.state == GameState.GAME_OVER:
                    if event.key == pygame.K_SPACE:
                        self.init_game()
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()
    
    def update(self, dt):
        """更新游戏状态"""
        if self.state == GameState.MENU:
            pass
        
        elif self.state == GameState.PLAYING:
            self.update_playing(dt)
        
        elif self.state == GameState.PAUSED:
            pass
        
        elif self.state == GameState.LEVEL_COMPLETE:
            self.level_complete_timer += 1
            if self.level_complete_timer >= self.level_complete_duration:
                self.next_level()
                self.level_complete_timer = 0
        
        elif self.state == GameState.GAME_OVER:
            pass
    
    def update_playing(self, dt):
        """更新游戏中的状态"""
        # 获取按键状态
        keys = pygame.key.get_pressed()
        
        # 记录玩家跳跃前的状态
        was_jumping = self.player.is_jumping
        old_position = self.player.get_position()
        
        # 处理玩家输入
        self.player.handle_input(keys)
        
        # 检测传送盘使用（在跳跃开始时检查）
        if self.player.is_jumping and not was_jumping:
            direction = self.player.jump_direction
            player_row, player_col = old_position
            
            # 检查是否尝试跳到不存在的方块（可能使用传送盘）
            target_row = player_row + direction[0]
            target_col = player_col + direction[1]
            
            if not self.grid.has_cube(target_row, target_col):
                # 检查是否有传送盘可用
                disc = self.disc_manager.check_disc_use(self.player, direction)
                if disc:
                    # 使用传送盘
                    dest_row, dest_col = self.disc_manager.use_disc(disc)
                    
                    # 立即传送（取消当前跳跃）
                    self.player.is_jumping = False
                    self.player.jump_progress = 0
                    self.player.row = dest_row
                    self.player.col = dest_col
                    self.player.update_screen_position()
                    
                    # 传送盘分数
                    self.score += SCORE_DISC
        
        # 更新玩家
        self.player.update(dt)
        
        # 检测玩家跳跃完成
        if not self.player.is_jumping and was_jumping:
            # 跳跃完成，检查是否成功落地
            player_pos = self.player.get_position()
            
            # 检查是否有方块
            if not self.grid.has_cube(*player_pos):
                # 玩家掉落了！
                self.lose_life()
            else:
                # 检查方块颜色变化
                cube = self.grid.get_cube(*player_pos)
                if cube and cube.change_color():
                    self.score += SCORE_CUBE
        
        # 更新敌人
        enemy_collision = self.enemy_manager.update(dt)
        
        # 检测敌人碰撞
        if not self.player.is_jumping:
            player_pos = self.player.get_position()
            if self.enemy_manager.check_collision(*player_pos):
                self.lose_life()
        
        # 更新传送盘
        self.disc_manager.update(dt)
        
        # 检查关卡是否完成
        if self.grid.is_complete():
            self.state = GameState.LEVEL_COMPLETE
            self.level_complete_timer = 0
    
    def draw(self):
        """绘制游戏"""
        # 背景
        self.screen.fill(BLACK)
        
        if self.state == GameState.MENU:
            self.ui.draw_start_menu(self.screen)
        
        elif self.state == GameState.PLAYING or self.state == GameState.PAUSED:
            self.draw_game_scene()
            self.draw_hud()
            
            if self.state == GameState.PAUSED:
                self.ui.draw_pause_menu(self.screen)
        
        elif self.state == GameState.LEVEL_COMPLETE:
            self.draw_game_scene()
            self.draw_hud()
            self.ui.draw_level_complete(self.screen, self.level, SCORE_LEVEL)
        
        elif self.state == GameState.GAME_OVER:
            self.ui.draw_game_over(self.screen, self.score, self.level)
        
        # 更新显示
        pygame.display.flip()
    
    def draw_game_scene(self):
        """绘制游戏场景"""
        # 绘制传送盘（在底层）
        if self.disc_manager:
            self.disc_manager.draw(self.screen, self.assets)
        
        # 绘制网格（立方体）
        if self.grid:
            self.grid.draw(self.screen, self.assets)
        
        # 绘制敌人
        if self.enemy_manager:
            self.enemy_manager.draw(self.screen, self.assets)
        
        # 绘制玩家
        if self.player:
            self.player.draw(self.screen, self.assets)
    
    def draw_hud(self):
        """绘制HUD"""
        # 生命值
        self.ui.draw_lives(self.screen, self.lives, STARTING_LIVES, self.assets, 20, 20)
        
        # 分数
        self.ui.draw_score(self.screen, self.score, 20, 60)
        
        # 关卡
        self.ui.draw_level(self.screen, self.level, 20, 100)
        
        # 进度
        if self.grid:
            completed, total = self.grid.get_progress()
            self.ui.draw_progress(self.screen, completed, total, 20, 140)
        
        # 控制提示
        self.ui.draw_controls_hint(self.screen)
    
    def run(self):
        """运行游戏主循环"""
        while True:
            # 控制帧率
            dt = self.clock.tick(FPS)
            
            # 处理事件
            self.handle_events()
            
            # 更新
            self.update(dt)
            
            # 绘制
            self.draw()
