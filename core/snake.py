"""
core/snake.py

SNAKE - Logic only, NO drawing here.

This class knows:
- Where the snake is
- Where it is going
- How to move
- How to grow
- If it hit itself

It does NOT know how to draw itself on screen.
Drawing is in ui/renderer.py. That's separation of concerns.
"""

# We import config to know grid size and start position
from config import GRID_WIDTH, GRID_HEIGHT, SNAKE_START_X, SNAKE_START_Y, SNAKE_START_LENGTH

class Snake:
    """
    Represents the snake as a list of (x, y) positions.
    Position [0] is always the HEAD.
    Positions are in GRID cells, not pixels. Example: (20, 15)
    """

    def __init__(self):
        """Create a new snake in the middle, moving right."""
        # Start direction: moving right (1, 0)
        # x = +1 means right, y = 0 means no vertical movement
        self.direction = (1, 0)

        # Next direction is stored separately.
        # Why? So player can't reverse in 1 frame and kill himself.
        # Example: going right, press left quickly -> we ignore it.
        self.next_direction = (1, 0)

        # Build the body: head + segments to the left
        # Head at (20, 15), then (19, 15), then (18, 15)
        self.body = []
        for i in range(SNAKE_START_LENGTH):
            self.body.append((SNAKE_START_X - i, SNAKE_START_Y))

    def get_head(self):
        """Return head position (x, y). Head is always body[0]."""
        return self.body[0]

    def set_direction(self, new_direction):
        """
        Change direction, but never allow 180-degree reversal.
        new_direction is a tuple: (dx, dy)
        Example: (1, 0) = right, (-1, 0) = left, (0, -1) = up, (0, 1) = down
        """
        # Current direction
        dx, dy = self.direction
        # New direction the player wants
        new_dx, new_dy = new_direction

        # Check if new direction is opposite of current.
        # If we go right (1, 0), we cannot go left (-1, 0) because 1 == -(-1)
        # If it IS opposite, ignore it. Player must turn first.
        if (new_dx == -dx and new_dy == -dy):
            return

        # If it's not opposite, store it as next direction.
        # We don't apply it immediately, we apply it on next move().
        # This prevents 2 quick turns in 1 frame causing suicide.
        self.next_direction = new_direction

    def move(self):
        """Move snake one cell in current direction."""
        # Apply the stored direction
        self.direction = self.next_direction

        # Get current head
        head_x, head_y = self.get_head()

        # Calculate new head position
        # dx, dy is direction. Example: moving right: (1, 0)
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        # Insert new head at front of list
        # Old head becomes neck, etc.
        self.body.insert(0, new_head)

        # Remove last segment (tail) because snake didn't eat.
        # If snake ate, Game will call grow() and NOT remove tail.
        # For now, move() always removes tail. Game controls grow.
        self.body.pop()

    def grow(self):
        """
        Make snake grow by 1.
        How? We duplicate the tail.
        Next time move() runs, tail will stay, so snake gets longer.
        Simpler: we just add one extra segment at tail position.
        """
        # Tail is last element. We add a copy of it.
        # On next move, the copy stays, so length +1.
        tail = self.body[-1]
        self.body.append(tail)

    def check_self_collision(self):
        """
        Return True if head hits its own body.
        We check if head position appears in body[1:] (body without head).
        """
        head = self.get_head()
        # body[1:] = body without head. If head is in there, collision.
        return head in self.body[1:]

    def check_wall_collision(self):
        """
        Return True if head is outside the grid.
        Grid goes from 0 to GRID_WIDTH-1 and 0 to GRID_HEIGHT-1.
        """
        head_x, head_y = self.get_head()

        # Check left / right walls
        if head_x < 0 or head_x >= GRID_WIDTH:
            return True
        # Check top / bottom walls
        if head_y < 0 or head_y >= GRID_HEIGHT:
            return True

        return False

    def reset(self):
        """Reset snake to start position. Used after Game Over -> Restart."""
        # Just create a fresh snake by re-running __init__
        self.__init__()