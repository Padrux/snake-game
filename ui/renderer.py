"""
ui/renderer.py

RENDERER - Drawing ONLY. No game logic here.

This file knows HOW to draw:
- Background
- Grid
- Snake
- Food
- Score
- Game Over text

It does NOT know WHY snake moves or when game is over.
It just asks Game for positions and draws them.
"""

# pygame for drawing
import pygame

# Import all settings from config
from config import (
    WINDOW_WIDTH, WINDOW_HEIGHT, CELL_SIZE,
    COLOR_BACKGROUND, COLOR_SNAKE, COLOR_SNAKE_HEAD,
    COLOR_FOOD, COLOR_TEXT, COLOR_GRID,
    FONT_SIZE_SCORE, FONT_SIZE_GAME_OVER
)

class Renderer:
    """Draws the game on screen."""

    def __init__(self, screen):
        """
        screen is the pygame window created in main.py.
        We store it so we can draw on it later.
        """
        self.screen = screen

        # Create fonts once, not every frame (performance).
        # None = default pygame font.
        self.font_score = pygame.font.SysFont(None, FONT_SIZE_SCORE)
        self.font_game_over = pygame.font.SysFont(None, FONT_SIZE_GAME_OVER)

    def _draw_grid(self):
        """
        Draw subtle grid lines.
        This is optional, just makes it look professional.
        _ at start = private method, only used inside this class.
        """
        # Vertical lines
        for x in range(0, WINDOW_WIDTH, CELL_SIZE):
            pygame.draw.line(self.screen, COLOR_GRID, (x, 0), (x, WINDOW_HEIGHT))
        # Horizontal lines
        for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
            pygame.draw.line(self.screen, COLOR_GRID, (0, y), (WINDOW_WIDTH, y))

    def _draw_snake(self, snake):
        """
        Draw snake.
        snake is a Snake object. We loop its body.
        body[0] = head, rest = body.
        """
        for index, (grid_x, grid_y) in enumerate(snake.body):
            # Convert grid position to pixel position
            # Example: grid (2, 3) * CELL_SIZE 20 = pixel (40, 60)
            pixel_x = grid_x * CELL_SIZE
            pixel_y = grid_y * CELL_SIZE

            # Rectangle for this segment
            # We leave 1 pixel gap so segments look separate, professional.
            rect = pygame.Rect(pixel_x + 1, pixel_y + 1, CELL_SIZE - 2, CELL_SIZE - 2)

            # Head is darker green, body is normal green
            if index == 0:
                color = COLOR_SNAKE_HEAD
            else:
                color = COLOR_SNAKE

            pygame.draw.rect(self.screen, color, rect)

    def _draw_food(self, food):
        """Draw food as a red square."""
        # Get food grid position
        grid_x, grid_y = food.get_position()

        # Convert to pixels
        pixel_x = grid_x * CELL_SIZE
        pixel_y = grid_y * CELL_SIZE

        # Same 1 pixel gap trick
        rect = pygame.Rect(pixel_x + 1, pixel_y + 1, CELL_SIZE - 2, CELL_SIZE - 2)
        pygame.draw.rect(self.screen, COLOR_FOOD, rect)

    def _draw_score(self, score):
        """Draw score top-left: 'Score: 5'."""
        # Render text to an image
        text_image = self.font_score.render(f"Score: {score}", True, COLOR_TEXT)
        # Draw it at pixel (10, 10) - top left corner
        self.screen.blit(text_image, (10, 10))

    def _draw_game_over(self):
        """Draw 'GAME OVER' in the middle + 'Press R to restart'."""
        # Main text
        text_image = self.font_game_over.render("GAME OVER", True, COLOR_TEXT)
        # Center it: get rectangle, set its center to window center
        text_rect = text_image.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 20))
        self.screen.blit(text_image, text_rect)

        # Small restart hint below
        hint_image = self.font_score.render("Press R to restart - Q to quit", True, COLOR_TEXT)
        hint_rect = hint_image.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 30))
        self.screen.blit(hint_image, hint_rect)

    def draw(self, game):
        """
        Main draw method. Called every frame by main.py.
        game is the Game object with snake, food, score, game_over.
        """
        # 1. Fill background
        self.screen.fill(COLOR_BACKGROUND)

        # 2. Draw grid
        self._draw_grid()

        # 3. Draw food and snake
        self._draw_food(game.food)
        self._draw_snake(game.snake)

        # 4. Draw score
        self._draw_score(game.score)

        # 5. If game over, draw Game Over on top
        if game.game_over:
            self._draw_game_over()

        # 6. Show everything on screen
        # pygame draws to a buffer, flip() shows it.
        pygame.display.flip()