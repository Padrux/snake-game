"""
core/game.py

GAME - The brain. Connects Snake + Food.

This class knows:
- The snake
- The food
- The score
- If game is over

It does NOT handle keyboard or drawing.
- Keyboard is in main.py
- Drawing is in ui/renderer.py

This is the rule: Game = logic only.
"""

# Import our classes
from core.snake import Snake
from core.food import Food

class Game:
    """Controls the whole game state."""

    def __init__(self):
        """Start a new game: fresh snake, fresh food, score 0."""
        # Create snake
        self.snake = Snake()
        # Create food, avoiding snake body
        self.food = Food(self.snake.body)
        # Score starts at 0
        self.score = 0
        # Game Over flag starts False
        self.game_over = False

    def reset(self):
        """Restart game after Game Over."""
        # Just re-run __init__ to get fresh state
        self.__init__()

    def update(self):
        """
        Called every frame by main.py.
        This is the main game step:
        1. Move snake
        2. Check wall / self collision -> Game Over
        3. Check if snake ate food -> Grow + Score + New food
        """
        # If game is already over, do nothing
        if self.game_over:
            return

        # 1. Move snake one cell
        self.snake.move()

        # 2. Check collisions
        # If snake hit wall OR hit itself -> Game Over
        if self.snake.check_wall_collision() or self.snake.check_self_collision():
            self.game_over = True
            return

        # 3. Check if snake ate food
        # Head position == Food position?
        if self.snake.get_head() == self.food.get_position():
            # Snake grows by 1
            self.snake.grow()
            # Score +1
            self.score += 1
            # Spawn new food, avoiding new snake body
            self.food.spawn(self.snake.body)

    def set_direction(self, direction):
        """
        Pass direction to snake.
        main.py calls this when player presses arrow key.
        direction is (dx, dy). Example: (1, 0) = right.
        """
        # We don't move here, we just tell snake where to go next.
        # Snake will apply it on next update().
        self.snake.set_direction(direction)