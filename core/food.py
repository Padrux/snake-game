"""
core/food.py

FOOD - Logic only, NO drawing here.

Food knows:
- Where it is (x, y) in grid cells
- How to spawn in a random empty cell

It does NOT know how to draw itself.
Drawing is in ui/renderer.py.
"""

# random = to pick random positions
import random

# Import grid size from config
from config import GRID_WIDTH, GRID_HEIGHT

class Food:
    """Represents one piece of food on the grid."""

    def __init__(self, snake_body):
        """
        Create food in a random position.
        snake_body is passed so we don't spawn food ON the snake.
        """
        # Start with a dummy position, then spawn for real
        self.position = (0, 0)
        self.spawn(snake_body)

    def get_position(self):
        """Return food position (x, y)."""
        return self.position

    def spawn(self, snake_body):
        """
        Pick a random empty cell.
        Empty = not occupied by snake body.
        """
        while True:
            # Pick random x: 0 to GRID_WIDTH-1
            # Pick random y: 0 to GRID_HEIGHT-1
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            new_position = (x, y)

            # If this position is NOT on the snake, we accept it
            if new_position not in snake_body:
                self.position = new_position
                break
            # If it IS on the snake, loop again and pick another.
            # This loop always ends because grid is bigger than snake.