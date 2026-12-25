import os
from maze import Maze
from player import Player


class MazeGame:
    """Управляет меню, уровнями, настройками и статистикой игры."""

    DEFAULT_CONTROLS = {
        "w": (0, -1),
        "s": (0, 1),
        "a": (-1, 0),
        "d": (1, 0),
    }

    def __init__(self):
        self.level = 1
        self.completed_levels = 0
        self.moves = 0
        self.controls = self.DEFAULT_CONTROLS.copy()
        self.running = True

    @staticmethod
    def clear_screen():
        os.system("cls" if os.name == "nt" else "clear")

    @staticmethod
    def pause():
        input("\nНажми Enter, чтобы продолжить...")

    def show_menu(self):
        self.clear_screen()
        print("╔══════════════════════════════════╗")
        print("║              ЛАБИРИНТ            ║")
        print("╚══════════════════════════════════╝")
        print(f"Пройдено уровней: {self.completed_levels}")
        print(f"Текущий уровень:  {self.level}")
        print("\n1. Играть")
        print("2. Управление")
        print("3. Выход")
        return input("\nВыбери действие: ").strip()

    def show_controls(self):
        self.clear_screen()
        print("УПРАВЛЕНИЕ")
        print("Текущие клавиши:")
        print(f"Вверх:  {self._key_for((0, -1)).upper()}")
        print(f"Вниз:   {self._key_for((0, 1)).upper()}")
        print(f"Влево:  {self._key_for((-1, 0)).upper()}")
        print(f"Вправо: {self._key_for((1, 0)).upper()}")
        print("\nЧтобы изменить управление, введи четыре разные буквы.")
        print("Порядок: вверх, вниз, влево, вправо.")
        answer = input("Новые клавиши (например, W S A D) или Enter для отмены: ")
        keys = answer.lower().split()

        if len(keys) == 4 and all(len(key) == 1 for key in keys) and len(set(keys)) == 4:
            self.controls = {
                keys[0]: (0, -1),
                keys[1]: (0, 1),
                keys[2]: (-1, 0),
                keys[3]: (1, 0),
            }
            print("Управление обновлено!")
        elif answer.strip():
            print("Не получилось: нужны четыре разные одиночные буквы.")

        self.pause()

    def _key_for(self, direction):
        for key, value in self.controls.items():
            if value == direction:
                return key
        return "?"

    def create_level(self):
        # Размеры постепенно увеличиваются, но остаются удобными для терминала.
        size = min(11 + (self.level - 1) * 2, 25)
        maze = Maze(size, size)
        player = Player(*maze.start)
        return maze, player

    def play_level(self):
        maze, player = self.create_level()
        level_moves = 0
        status_message = ""

        while True:
            self.clear_screen()
            print(f"УРОВЕНЬ {self.level}    ХОДЫ: {level_moves}")
            print("Найди выход E. Ты обозначен символом @.")
            maze.draw(player)
            if status_message:
                print(f"\n{status_message}")
            print("\nУправление: " + " / ".join(
                f"{key.upper()} — {self._direction_name(direction)}"
                for key, direction in self.controls.items()
            ))
            print("Введите Q, чтобы вернуться в меню.")

            command = input("\nТвой ход: ").strip().lower()

            if command == "q":
                return False

            if command not in self.controls:
                print("Неизвестная команда.")
                self.pause()
                continue

            dx, dy = self.controls[command]
            if player.move(dx, dy, maze):
                status_message = ""
                level_moves += 1
                self.moves += 1

                if maze.is_exit(player.x, player.y):
                    self.completed_levels += 1
                    self.clear_screen()
                    print(f"Уровень {self.level} пройден!")
                    print(f"Количество ходов: {level_moves}")
                    self.level += 1
                    self.pause()
                    return True
            else:
                status_message = "Там стена! Попробуй другой путь."

    @staticmethod
    def _direction_name(direction):
        names = {
            (0, -1): "вверх",
            (0, 1): "вниз",
            (-1, 0): "влево",
            (1, 0): "вправо",
        }
        return names[direction]

    def run(self):
        while self.running:
            choice = self.show_menu()

            if choice == "1":
                self.play_level()
            elif choice == "2":
                self.show_controls()
            elif choice == "3":
                self.running = False
            else:
                print("Выбери 1, 2 или 3.")
                self.pause()

        self.clear_screen()
        print("Спасибо за игру!")
        print(f"Пройдено уровней: {self.completed_levels}")
        print(f"Всего успешных перемещений: {self.moves}")


if __name__ == "__main__":
    MazeGame().run()
