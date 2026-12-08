from game.endings import determine_ending, display_ending
from game.menu import main_menu
from game.results import complete_run
from game.story import run_story


def main() -> None:
    """Запускает игру."""
    print("=" * 40)
    print("       ПОСЛЕДНЯЯ ПУБЛИКАЦИЯ")
    print("=" * 40)
    print("Добро пожаловать в Блэквуд!")
    print("2006 год")

    while True:
        action = main_menu()

        if action == "new_game":
            state = run_story()
            ending = determine_ending(state)

            display_ending(ending)
            complete_run(ending)

            print("\nРезультат расследования сохранён.")

        elif action == "exit":
            print("\nСпасибо за игру. До встречи в Блэквуде!")
            break


if __name__ == "__main__":
    main()
