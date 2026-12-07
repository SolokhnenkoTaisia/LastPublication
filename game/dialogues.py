
from dataclasses import dataclass
from typing import Callable

from game.characters import get_character


@dataclass
class DialogueOption:
    """Вариант ответа игрока."""

    text: str
    response: str
    points: int = 0
    information: str | None = None


@dataclass
class Dialogue:
    """Диалог с персонажем."""

    character_id: str
    introduction: str
    options: list[DialogueOption]


@dataclass
class DialogueResult:
    """Результат выбора игрока в диалоге."""

    points: int
    information: str | None


DIALOGUES: dict[str, Dialogue] = {
    "robert_first_meeting": Dialogue(
        character_id="robert",
        introduction=(
            "Моргенштерн, я надеюсь, вы понимаете, "
            "насколько серьёзное дело вам поручили."
        ),
        options=[
            DialogueOption(
                text="Я понимаю ответственность. Расскажите, что известно.",
                response=(
                    "Хорошо. Тогда начнём с материалов дела. "
                    "Пока у нас больше вопросов, чем ответов."
                ),
                points=1,
                information=(
                    "Начальник полиции готов предоставить Ноа "
                    "материалы расследования."
                ),
            ),
            DialogueOption(
                text="Почему вы решили поручить это дело именно мне?",
                response=(
                    "Потому что у меня нет другого выбора. "
                    "Но не заставляйте меня пожалеть об этом."
                ),
                points=0,
            ),
            DialogueOption(
                text="Я способен справиться без ваших наставлений.",
                response=(
                    "Самоуверенность ещё никому не помогала. "
                    "Следите за своими словами, детектив."
                ),
                points=-1,
            ),
        ],
    ),
}


def run_dialogue(
    dialogue_id: str,
    input_func: Callable[[str], str] | None = None,
    output_func: Callable[[str], None] | None = None,
) -> DialogueResult:
    """Запускает диалог и возвращает результат выбора игрока."""

    if dialogue_id not in DIALOGUES:
        raise KeyError(f"Неизвестный диалог: {dialogue_id}")

    read_input = input_func or input
    show_output = output_func or print

    dialogue = DIALOGUES[dialogue_id]
    character = get_character(dialogue.character_id)

    show_output(f"\n{character.name}")
    show_output(dialogue.introduction)

    show_output("\nВарианты ответа:")

    for index, option in enumerate(dialogue.options, start=1):
        show_output(f"{index}. {option.text}")

    while True:
        choice = read_input("\nВаш выбор: ")

        try:
            choice_number = int(choice)
        except ValueError:
            show_output("Введите номер варианта.")
            continue

        if 1 <= choice_number <= len(dialogue.options):
            break

        show_output("Такого варианта нет. Попробуйте ещё раз.")

    selected_option = dialogue.options[choice_number - 1]

    show_output(f"\n{character.name}: {selected_option.response}")

    if selected_option.information:
        show_output(f"\nПолучена информация: {selected_option.information}")

    return DialogueResult(
        points=selected_option.points,
        information=selected_option.information,
    )
