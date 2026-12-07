
import pytest

from game.characters import CHARACTERS
from game.dialogues import (
    DIALOGUES,
    Dialogue,
    DialogueOption,
    run_dialogue,
)


EXPECTED_DIALOGUES = {
    "robert_first_meeting",
    "sally_information",
    "frederick_first_examination",
    "martin_conversation",
    "martin_case_details",
    "robert_second_case",
    "frederick_second_case",
    "victoria_colleague",
    "matthew_first_meeting",
    "sally_victoria_connection",
    "robert_third_case",
    "sally_suspect_list",
    "madison_interrogation",
    "daniel_interrogation",
    "elizabeth_interrogation",
    "oliver_witness",
    "emily_witness_first",
    "martin_new_victim",
    "robert_old_case",
    "frederick_fourth_case",
    "emily_sarah_documents",
    "oliver_second_interview",
    "sally_north_house_history",
    "martin_matthew_articles",
    "robert_north_house_report",
    "sally_final_evidence",
    "robert_final_briefing",
    "matthew_final_conversation",
    "matthew_victims_conversation",
    "matthew_contradiction",
}


def test_all_expected_dialogues_exist():
    """Проверяет наличие всех запланированных диалогов."""
    assert EXPECTED_DIALOGUES.issubset(DIALOGUES.keys())


def test_dialogues_have_correct_structure():
    """Проверяет заполненность диалогов."""
    for dialogue in DIALOGUES.values():
        assert dialogue.character_id in CHARACTERS
        assert dialogue.introduction
        assert dialogue.options
        assert len(dialogue.options) >= 2

        for option in dialogue.options:
            assert option.text
            assert option.response


def test_all_dialogues_can_be_started():
    """Проверяет запуск каждого диалога."""
    for dialogue_id, dialogue in DIALOGUES.items():
        available_flags = {
            option.required_flag
            for option in dialogue.options
            if option.required_flag is not None
        }

        result = run_dialogue(
            dialogue_id,
            input_func=lambda _: "1",
            output_func=lambda _: None,
            available_information=available_flags,
        )

        assert isinstance(result.points, int)


def test_dialogue_returns_selected_option_points():
    """Проверяет начисление очков за выбранный ответ."""
    dialogue = next(iter(DIALOGUES.values()))
    option = dialogue.options[0]

    result = run_dialogue(
        next(iter(DIALOGUES)),
        input_func=lambda _: "1",
        output_func=lambda _: None,
    )

    assert result.points == option.points


def test_dialogue_returns_selected_option_information():
    """Проверяет передачу дополнительной информации."""
    for dialogue_id, dialogue in DIALOGUES.items():
        available_flags = {
            option.required_flag
            for option in dialogue.options
            if option.required_flag is not None
        }

        result = run_dialogue(
            dialogue_id,
            input_func=lambda _: "1",
            output_func=lambda _: None,
            available_information=available_flags,
        )

        assert result.information == dialogue.options[0].information


def test_dialogue_returns_granted_flag():
    """Проверяет выдачу сюжетных флагов."""
    for dialogue_id, dialogue in DIALOGUES.items():
        available_flags = {
            option.required_flag
            for option in dialogue.options
            if option.required_flag is not None
        }

        result = run_dialogue(
            dialogue_id,
            input_func=lambda _: "1",
            output_func=lambda _: None,
            available_information=available_flags,
        )

        assert result.granted_flag == dialogue.options[0].grants_flag


def test_invalid_choice_does_not_crash():
    """Проверяет повторный ввод при неправильном выборе."""
    dialogue_id = next(iter(DIALOGUES))

    answers = iter(["999", "1"])

    result = run_dialogue(
        dialogue_id,
        input_func=lambda _: next(answers),
        output_func=lambda _: None,
    )

    assert isinstance(result.points, int)


def test_conditional_dialogue_option_exists():
    """Проверяет наличие вариантов с сюжетными условиями."""
    conditional_options = [
        option
        for dialogue in DIALOGUES.values()
        for option in dialogue.options
        if option.required_flag is not None
    ]

    assert conditional_options


def test_dialogue_options_have_valid_points():
    """Проверяет тип начисляемых очков."""
    for dialogue in DIALOGUES.values():
        for option in dialogue.options:
            assert isinstance(option.points, int)




def test_unknown_dialogue_raises_key_error():
    with pytest.raises(KeyError):
        run_dialogue(
            "unknown_dialogue",
            input_func=lambda _: "1",
            output_func=lambda _: None,
        )


def test_dialogue_without_available_options_raises_value_error(monkeypatch):
    """Проверяет ошибку, если все варианты ответа недоступны."""

    test_dialogue = Dialogue(
        character_id="robert",
        introduction="Тестовый диалог.",
        options=[
            DialogueOption(
                text="Закрытый вариант",
                response="Этот вариант недоступен.",
                required_flag="secret_flag",
            )
        ],
    )

    monkeypatch.setitem(
        DIALOGUES,
        "test_conditional_dialogue",
        test_dialogue,
    )

    with pytest.raises(ValueError):
        run_dialogue(
            "test_conditional_dialogue",
            input_func=lambda _: "1",
            output_func=lambda _: None,
        )


def test_invalid_text_and_number_are_rejected():
    dialogue_id = "robert_first_meeting"
    answers = iter(["abc", "999", "1"])
    messages = []

    result = run_dialogue(
        dialogue_id,
        input_func=lambda _: next(answers),
        output_func=messages.append,
    )

    assert isinstance(result.points, int)
    assert "Введите номер варианта." in messages
    assert "Такого варианта нет. Попробуйте ещё раз." in messages
