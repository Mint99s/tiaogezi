# -*- coding: utf-8 -*-
"""
Q*bert风格跳格子游戏 - 主入口文件
"""
import pygame
from game import Game

def main():
    pygame.init()
    game = Game()
    game.run()
    pygame.quit()

if __name__ == "__main__":
    main()
