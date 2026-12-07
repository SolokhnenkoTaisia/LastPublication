
from game.results import display_results


def main_menu() -> str:
    """Отображает главное меню и возвращает выбранное действие."""
    while True:
        print("\n" + "=" * 40)
        print("       ПОСЛЕДНЯЯ ПУБЛИКАЦИЯ")
        print("=" * 40)
        print("1. Новая игра")
        print("2. Результаты")
        print("3. Выход")
        print("=" * 40)

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            return "new_game"

        if choice == "2":
            display_results()
            continue

        if choice == "3":
            return "exit"

        print("\nНеверный ввод. Выберите пункт от 1 до 3.")
