
from game.menu import main_menu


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
            print("\nНовая игра пока находится в разработке.")

        elif action == "exit":
            print("\nСпасибо за игру. До встречи в Блэквуде!")
            break


if __name__ == "__main__":
    main()
