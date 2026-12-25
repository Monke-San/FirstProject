from maze import Maze
from player import Player
from renderer import Renderer


class MazeGame:
    """Управляет логикой игры, уровнями, настройками и статистикой."""

    DEFAULT_CONTROLS = {
        "w": (0, -1),
        "s": (0, 1),
        "a": (-1, 0),
        "d": (1, 0),
    }

    def __init__(self, renderer=None):
        self.level = 1
        self.completed_levels = 0
        self.moves = 0
        self.controls = self.DEFAULT_CONTROLS.copy()
        self.running = True
        self.renderer = renderer or Renderer()

    @staticmethod
    def pause():
        input("\nНажми Enter, чтобы продолжить...")

    def configure_controls(self):
        self.renderer.show_controls_screen(
            self._key_for((0, -1)),
            self._key_for((0, 1)),
            self._key_for((-1, 0)),
            self._key_for((1, 0)),
        )
        answer = input("Новые клавиши (например, W S A D) или Enter для отмены: ")
        keys = answer.lower().split()

        if (
            len(keys) == 4
            and all(len(key) == 1 and key.isalpha() for key in keys)
            and len(set(keys)) == 4
            and "q" not in keys
        ):
            self.controls = {
                keys[0]: (0, -1),
                keys[1]: (0, 1),
                keys[2]: (-1, 0),
                keys[3]: (1, 0),
            }
            self.renderer.show_message("Управление обновлено!")
        elif answer.strip():
            self.renderer.show_message("Не получилось: нужны 4 разные буквы (кроме Q).")

        self.pause()

    def _key_for(self, direction):
        for key, value in self.controls.items():
            if value == direction:
                return key
        return "?"

    def create_level(self):
        size = min(11 + (self.level - 1) * 2, 25)
        maze = Maze(size, size)
        player = Player(*maze.start)
        return maze, player

    def _get_controls_hint(self):
        return " / ".join(
            f"{key.upper()} — {self._direction_name(direction)}"
            for key, direction in self.controls.items()
        )

    def play_level(self):
        maze, player = self.create_level()
        level_moves = 0
        status_message = ""

        while True:
            self.renderer.show_level(
                self.level,
                level_moves,
                maze,
                player,
                self._get_controls_hint(),
                status_message,
            )

            command = input("\nТвой ход: ").strip().lower()

            if command == "q":
                return False

            if command not in self.controls:
                self.renderer.show_message("Неизвестная команда.")
                self.pause()
                continue

            dx, dy = self.controls[command]
            if player.move(dx, dy, maze):
                status_message = ""
                level_moves += 1
                self.moves += 1

                if maze.is_exit(player.x, player.y):
                    self.completed_levels += 1
                    self.renderer.show_level_complete(self.level, level_moves)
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
            self.renderer.show_menu(self.completed_levels, self.level)
            choice = input("\nВыбери действие: ").strip()

            if choice == "1":
                self.play_level()
            elif choice == "2":
                self.configure_controls()
            elif choice == "3":
                self.running = False
            else:
                self.renderer.show_message("Выбери 1, 2 или 3.")
                self.pause()

        self.renderer.show_goodbye(self.completed_levels, self.moves)


if __name__ == "__main__":
    MazeGame().run()
