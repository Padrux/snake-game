"""
main.py

SNAKE GAME - Entry point.

This file ONLY:
- Creates window
- Handles keyboard
- Runs the game loop

No snake logic here. No drawing here.
- Logic is in core/game.py
- Drawing is in ui/renderer.py

This is clean architecture: main.py is thin.
"""

# pygame for window + input
import pygame

# Import settings
from config import WINDOW_WIDTH, WINDOW_HEIGHT, FPS

# Import our classes
from core.game import Game
from ui.renderer import Renderer

def main():
    """Run the game."""

    # 1. Start pygame
    pygame.init()

    # 2. Create window: 800x600, title "Snake - Padrux"
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Snake - Padrux")

    # 3. Create clock to control speed (FPS)
    clock = pygame.time.Clock()

    # 4. Create Game (logic) and Renderer (drawing)
    game = Game()
    renderer = Renderer(screen)

    # 5. Game loop flag - True while game runs
    running = True

    # 6. MAIN GAME LOOP - runs until player quits
    while running:
        # --- A. HANDLE EVENTS (keyboard, quit button) ---
        for event in pygame.event.get():
            # Player clicked X button -> quit
            if event.type == pygame.QUIT:
                running = False

            # Player pressed a key
            if event.type == pygame.KEYDOWN:
                # Arrow keys / WASD - change snake direction
                # Direction is (dx, dy)
                if event.key in (pygame.K_UP, pygame.K_w):
                    game.set_direction((0, -1))  # Up: y -1
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    game.set_direction((0, 1))   # Down: y +1
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    game.set_direction((-1, 0))  # Left: x -1
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    game.set_direction((1, 0))   # Right: x +1

                # R = Restart, only useful when Game Over
                elif event.key == pygame.K_r:
                    game.reset()

                # Q = Quit
                elif event.key == pygame.K_q:
                    running = False

        # --- B. UPDATE GAME LOGIC ---
        # Move snake, check collisions, check food
        # Game.update() does all that. main.py doesn't know how.
        game.update()

        # --- C. DRAW EVERYTHING ---
        renderer.draw(game)

        # --- D. WAIT FOR NEXT FRAME ---
        # This makes game run at FPS speed (10 frames per second)
        # Without this, game would run as fast as PC can, unplayable.
        clock.tick(FPS)

    # 7. Clean quit
    pygame.quit()

# This is Python standard: only run main() if this file is run directly.
# If someone imports main.py, it won't auto-run the game.
if __name__ == "__main__":
    main()