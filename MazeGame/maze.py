import random


class Maze:
    """Создаёт, хранит и отображает лабиринт."""

    WALL = "█"
    FLOOR = " "
    EXIT = "E"

    def __init__(self, width: int, height: int):
        # Для алгоритма генерации удобнее использовать нечётные размеры.
        self.width = width if width % 2 == 1 else width + 1
        self.height = height if height % 2 == 1 else height + 1
        self.grid = []
        self.start = (1, 1)
        self.exit = (self.width - 2, self.height - 2)
        self.generate()

    def generate(self):
        """Генерирует проходимый лабиринт алгоритмом обхода в глубину."""
        self.grid = [
            [self.WALL for _ in range(self.width)]
            for _ in range(self.height)
        ]

        start_x, start_y = self.start
        self.grid[start_y][start_x] = self.FLOOR
        stack = [(start_x, start_y)]

        directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]

        while stack:
            x, y = stack[-1]
            neighbors = []

            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if (
                    1 <= nx < self.width - 1
                    and 1 <= ny < self.height - 1
                    and self.grid[ny][nx] == self.WALL
                ):
                    neighbors.append((nx, ny, dx, dy))

            if not neighbors:
                stack.pop()
                continue

            nx, ny, dx, dy = random.choice(neighbors)
            self.grid[y + dy // 2][x + dx // 2] = self.FLOOR
            self.grid[ny][nx] = self.FLOOR
            stack.append((nx, ny))

        exit_x, exit_y = self.exit
        self.grid[exit_y][exit_x] = self.EXIT

    def is_walkable(self, x: int, y: int) -> bool:
        """Проверяет, можно ли пройти в указанную клетку."""
        if not (0 <= x < self.width and 0 <= y < self.height):
            return False
        return self.grid[y][x] != self.WALL

    def is_exit(self, x: int, y: int) -> bool:
        return (x, y) == self.exit

    def draw(self, player):
        """Печатает лабиринт с учётом позиции игрока."""
        for y, row in enumerate(self.grid):
            line = []
            for x, cell in enumerate(row):
                if (x, y) == (player.x, player.y):
                    line.append("@")
                elif cell == self.EXIT:
                    line.append("E")
                elif cell == self.WALL:
                    line.append(self.WALL)
                else:
                    line.append(" ")
            print("".join(line))
