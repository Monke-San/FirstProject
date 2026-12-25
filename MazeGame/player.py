class Player:
    """Хранит позицию игрока и отвечает за его перемещение."""

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def move(self, dx: int, dy: int, maze) -> bool:
        """Перемещает игрока, если целевая клетка не является стеной."""
        new_x = self.x + dx
        new_y = self.y + dy

        if maze.is_walkable(new_x, new_y):
            self.x = new_x
            self.y = new_y
            return True

        return False
