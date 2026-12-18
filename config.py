"""
config.py

SNAKE GAME - Configuration

This file holds ONLY settings.
No game logic lives here.

Why? So if we want to change speed, colors or size,
we edit ONLY this file. We never touch the game code.
This is clean architecture.
"""

# --- WINDOW SETTINGS ---
# Window size in pixels. Must be divisible by CELL_SIZE.
WINDOW_WIDTH = 800   # Width of the game window
WINDOW_HEIGHT = 600  # Height of the game window

# --- GRID SETTINGS ---
# The game is a grid. Snake moves cell by cell, not pixel by pixel.
# This makes movement clean and collisions easy to check.
CELL_SIZE = 20  # Each cell is 20x20 pixels

# How many cells fit in the window?
# 800 / 20 = 40 columns, 600 / 20 = 30 rows
GRID_WIDTH = WINDOW_WIDTH // CELL_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // CELL_SIZE

# --- GAME SPEED ---
# Frames per second. Higher = faster snake.
# 10 is good for beginners, 15 is hard.
FPS = 10

# --- COLORS (R, G, B) ---
# We use RGB tuples. 0 = none, 255 = max.
COLOR_BACKGROUND = (15, 12, 30)   # deep dark purple-black
COLOR_SNAKE = (155, 105, 255)     # soft lavender purple - body
COLOR_SNAKE_HEAD = (110, 70, 210) # deeper purple - head
COLOR_FOOD = (255, 190, 60)       # warm gold
COLOR_TEXT = (230, 230, 245)     # soft white text
COLOR_GRID = (30, 25, 55)          # very subtle grid lines

# --- SNAKE START ---
# Snake starts in the middle of the grid.
SNAKE_START_X = GRID_WIDTH // 2
SNAKE_START_Y = GRID_HEIGHT // 2
SNAKE_START_LENGTH = 3  # Snake starts with 3 segments

# --- FONTS ---
FONT_SIZE_SCORE = 24  # Score text size
FONT_SIZE_GAME_OVER = 48  # Game Over text size