
import pytest

from game.characters import (
    CHARACTERS,
    Character,
    get_all_characters,
    get_character,
)


def test_characters_count() -> None:
    """Проверяет количество персонажей."""
    assert len(CHARACTERS) == 15


def test_all_characters_have_correct_type() -> None:
    """Проверяет тип объектов персонажей."""
    for character in CHARACTERS.values():
        assert isinstance(character, Character)


def test_all_characters_have_required_fields() -> None:
    """Проверяет заполнение обязательных полей."""
    for character in CHARACTERS.values():
        assert character.name
        assert character.age > 0
        assert character.role
        assert character.appearance
        assert character.personality
        assert character.secret


@pytest.mark.parametrize(
    ("character_id", "expected_name"),
    [
        ("noah", "Ноа Люциан Моргенштерн"),
        ("matthew", "Мэттью Джейкоб Райт"),
        ("robert", "Роберт Харри Уорд"),
        ("sally", "Салли Тина Флорес"),
        ("sarah", "Сара Луиза Беннетт"),
    ],
)
def test_get_character(
    character_id: str,
    expected_name: str,
) -> None:
    """Проверяет получение конкретного персонажа."""
    character = get_character(character_id)

    assert character.name == expected_name


def test_get_unknown_character() -> None:
    """Проверяет обработку неизвестного персонажа."""
    with pytest.raises(KeyError):
        get_character("unknown")


def test_get_all_characters() -> None:
    """Проверяет получение списка всех персонажей."""
    characters = get_all_characters()

    assert len(characters) == 15
    assert all(isinstance(character, Character) for character in characters)
