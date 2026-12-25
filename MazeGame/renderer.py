import os


class Renderer:
    """Отвечает за очистку консоли и отрисовку интерфейса игры."""

    @staticmethod
    def clear_screen():
        os.system("cls" if os.name == "nt" else "clear")

    def show_menu(self, completed_levels: int, current_level: int):
        self.clear_screen()
        print("╔══════════════════════════════════╗")
        print("║              ЛАБИРИНТ            ║")
        print("╚══════════════════════════════════╝")
        print(f"Пройдено уровней: {completed_levels}")
        print(f"Текущий уровень:  {current_level}")
        print("\n1. Играть")
        print("2. Управление")
        print("3. Выход")

    def show_controls_screen(self, up_key: str, down_key: str, left_key: str, right_key: str):
        self.clear_screen()
        print("УПРАВЛЕНИЕ")
        print("Текущие клавиши:")
        print(f"Вверх:  {up_key.upper()}")
        print(f"Вниз:   {down_key.upper()}")
        print(f"Влево:  {left_key.upper()}")
        print(f"Вправо: {right_key.upper()}")
        print("\nЧтобы изменить управление, введи четыре разные буквы.")
        print("Порядок: вверх, вниз, влево, вправо.")

    def show_level(self, level: int, level_moves: int, maze, player, controls_hint: str, status_message: str = ""):
        self.clear_screen()
        print(f"УРОВЕНЬ {level}    ХОДЫ: {level_moves}")
        print("Найди выход E. Ты обозначен символом @.")
        self.draw_maze(maze, player)

        if status_message:
            print(f"\n{status_message}")

        print(f"\nУправление: {controls_hint}")
        print("Введите Q, чтобы вернуться в меню.")

    @staticmethod
    def draw_maze(maze, player):
        for y, row in enumerate(maze.grid):
            line = []
            for x, cell in enumerate(row):
                if (x, y) == (player.x, player.y):
                    line.append("@")
                elif cell == maze.EXIT:
                    line.append("E")
                elif cell == maze.WALL:
                    line.append(maze.WALL)
                else:
                    line.append(" ")
            print("".join(line))

    def show_level_complete(self, level: int, level_moves: int):
        self.clear_screen()
        print(f"Уровень {level} пройден!")
        print(f"Количество ходов: {level_moves}")

    def show_goodbye(self, completed_levels: int, total_moves: int):
        self.clear_screen()
        print("Спасибо за игру!")
        print(f"Пройдено уровней: {completed_levels}")
        print(f"Всего успешных перемещений: {total_moves}")

    @staticmethod
    def show_message(text: str):
        print(text)
