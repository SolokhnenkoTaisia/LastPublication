
import pytest

from game.dialogues import DIALOGUES, DialogueResult, run_dialogue


def test_dialogue_exists() -> None:
    """Проверяет наличие тестового диалога."""
    assert "robert_first_meeting" in DIALOGUES


def test_dialogue_has_three_options() -> None:
    """Проверяет количество вариантов ответа."""
    dialogue = DIALOGUES["robert_first_meeting"]

    assert len(dialogue.options) == 3


def test_dialogue_returns_first_choice() -> None:
    """Проверяет результат первого варианта ответа."""
    result = run_dialogue(
        "robert_first_meeting",
        input_func=lambda _: "1",
        output_func=lambda _: None,
    )

    assert isinstance(result, DialogueResult)
    assert result.points == 1
    assert result.information is not None


def test_dialogue_returns_second_choice() -> None:
    """Проверяет результат второго варианта ответа."""
    result = run_dialogue(
        "robert_first_meeting",
        input_func=lambda _: "2",
        output_func=lambda _: None,
    )

    assert result.points == 0
    assert result.information is None


def test_dialogue_returns_third_choice() -> None:
    """Проверяет результат третьего варианта ответа."""
    result = run_dialogue(
        "robert_first_meeting",
        input_func=lambda _: "3",
        output_func=lambda _: None,
    )

    assert result.points == -1


def test_dialogue_handles_invalid_input() -> None:
    """Проверяет повторный запрос при неправильном вводе."""
    inputs = iter(["abc", "5", "1"])
    messages: list[str] = []

    result = run_dialogue(
        "robert_first_meeting",
        input_func=lambda _: next(inputs),
        output_func=messages.append,
    )

    assert result.points == 1
    assert "Введите номер варианта." in messages
    assert "Такого варианта нет. Попробуйте ещё раз." in messages


def test_unknown_dialogue_raises_error() -> None:
    """Проверяет обработку неизвестного диалога."""
    with pytest.raises(KeyError):
        run_dialogue("unknown")
