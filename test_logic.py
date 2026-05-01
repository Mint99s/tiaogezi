# -*- coding: utf-8 -*-
"""
Test script to verify cube coloring logic
"""
import sys
sys.path.insert(0, '.')

from cube import Cube, Grid
from config import COLOR_STAGES

def test_cube_coloring():
    """Test cube color change logic"""
    print("=== Testing Cube Coloring Logic ===")
    
    # Test Level 1 cubes (2 colors: need 1 jump)
    print("\n--- Level 1: 2 colors, need 1 jump to complete ---")
    cube1 = Cube(0, 0, color_stage_index=0)
    print(f"Initial: index={cube1.current_color_index}, complete={cube1.is_complete}")
    
    # First change
    result = cube1.change_color()
    print(f"After 1st jump: result={result}, index={cube1.current_color_index}, complete={cube1.is_complete}")
    assert cube1.is_complete == True, "Should be complete after 1 jump"
    assert result == True
    
    # Second change (already complete)
    result = cube1.change_color()
    print(f"After 2nd jump: result={result}, index={cube1.current_color_index}, complete={cube1.is_complete}")
    assert result == False, "Should return False when already complete"
    
    # Test Level 2 cubes (3 colors: need 2 jumps)
    print("\n--- Level 2: 3 colors, need 2 jumps to complete ---")
    cube2 = Cube(0, 0, color_stage_index=1)
    print(f"Initial: index={cube2.current_color_index}, complete={cube2.is_complete}")
    
    result = cube2.change_color()
    print(f"After 1st jump: result={result}, index={cube2.current_color_index}, complete={cube2.is_complete}")
    assert cube2.is_complete == False
    assert result == True
    
    result = cube2.change_color()
    print(f"After 2nd jump: result={result}, index={cube2.current_color_index}, complete={cube2.is_complete}")
    assert cube2.is_complete == True
    assert result == True
    
    print("\n=== All Cube Tests Passed! ===")

def test_grid():
    """Test grid logic"""
    print("\n=== Testing Grid Logic ===")
    
    # Level 1 grid
    grid = Grid(level=1)
    print(f"Level 1 grid: {len(grid.cubes)} cubes")
    
    # Count cubes
    total = len(grid.cubes)
    print(f"Total cubes: {total}")
    
    # All should start incomplete
    completed = sum(1 for c in grid.cubes.values() if c.is_complete)
    print(f"Initially completed: {completed}/{total}")
    assert completed == 0
    
    # Simulate player starting position (0,0) - color it once
    start_cube = grid.get_cube(0, 0)
    start_cube.change_color()
    completed = sum(1 for c in grid.cubes.values() if c.is_complete)
    print(f"After coloring start cube: {completed}/{total}")
    assert start_cube.is_complete == True  # Level 1 cube is complete with 1 jump
    
    # Color all cubes
    for cube in grid.cubes.values():
        while not cube.is_complete:
            cube.change_color()
    
    completed = sum(1 for c in grid.cubes.values() if c.is_complete)
    print(f"After coloring all: {completed}/{total}")
    assert grid.is_complete() == True
    
    print("\n=== All Grid Tests Passed! ===")

def test_level_3_colors():
    """Test level 3 cubes need 2 jumps (difficulty increases every 2 levels)"""
    print("\n=== Testing Level 3 Multi-Jump Cubes ===")
    print("Note: color_stage_index = (level-1)//2")
    print("  Level 1-2: index 0 (2 colors, 1 jump)")
    print("  Level 3-4: index 1 (3 colors, 2 jumps)")
    print("  Level 5+:  index 2+ (more colors)")
    
    # Level 3 uses color_stage_index 1 (3 colors)
    grid = Grid(level=3)
    
    # Get a cube from level 3 grid
    cube = grid.get_cube(0, 0)
    print(f"\nLevel 3 cube colors: {len(cube.colors)} stages")
    print(f"Initial: index={cube.current_color_index}, complete={cube.is_complete}")
    
    # First jump
    cube.change_color()
    print(f"After 1st jump: index={cube.current_color_index}, complete={cube.is_complete}")
    assert cube.is_complete == False, "Should NOT be complete after 1 jump (needs 2)"
    
    # Second jump
    cube.change_color()
    print(f"After 2nd jump: index={cube.current_color_index}, complete={cube.is_complete}")
    assert cube.is_complete == True, "Should be complete after 2 jumps"
    
    print("\n=== Level 3 Tests Passed! ===")

if __name__ == "__main__":
    test_cube_coloring()
    test_grid()
    test_level_3_colors()
    print("\n" + "="*50)
    print("ALL TESTS PASSED!")
    print("="*50)
