from collections.abc import Callable

from game.investigation import CLUES, InvestigationState
from game.results import ENDING_NAMES

GOOD_ENDING_POINTS = 25
NEUTRAL_ENDING_POINTS = 10
NEUTRAL_ENDING_CLUES = 7


ENDING_DESCRIPTIONS = {
    "good": (
        "Мэттью Райт разоблачён. Собранные доказательства подтвердили "
        "его причастность к убийствам и связь с трагедией North House. "
        "Ноа удалось восстановить события прошлого и установить мотив "
        "преступника. Мэттью арестован, дело передано в суд. "
        "Правда о North House наконец стала известна общественности. "
        "Начальник полиции признаёт заслуги Ноа."
    ),
    "neutral": (
        "Ноа удалось обнаружить связь между убийствами и трагедией "
        "North House. Мэттью Райт задержан для дальнейшего расследования, "
        "но собранных доказательств пока недостаточно для окончательного "
        "обвинения. Сам Мэттью отрицает причастность к преступлениям. "
        "Часть материалов старого дела так и не удалось восстановить. "
        "Правда стала известна лишь частично."
    ),
    "bad": (
        "Расследование зашло в тупик. Ноа не удалось собрать достаточно "
        "доказательств и установить причастность Мэттью Райта к убийствам. "
        "Начальник полиции отстраняет детектива от дела. Мэттью остаётся "
        "на свободе и публикует статью, в которой обвиняет полицию "
        "в неспособности раскрыть преступления. История North House "
        "так и остаётся нераскрытой."
    ),
}


def determine_ending(state: InvestigationState) -> str:
    """Определяет концовку по результатам расследования."""

    found_clues = len(state.found_clues)
    has_anna_connection = "anna_matthew_connection" in state.flags
    has_confrontation = "matthew_confronted" in state.flags

    if found_clues == len(CLUES) and state.points >= GOOD_ENDING_POINTS and has_anna_connection and has_confrontation:
        return "good"

    if found_clues >= NEUTRAL_ENDING_CLUES and state.points >= NEUTRAL_ENDING_POINTS:
        return "neutral"

    return "bad"


def display_ending(
    ending: str,
    output_func: Callable[[str], None] = print,
) -> None:
    """Показывает название и описание полученной концовки."""

    if ending not in ENDING_NAMES:
        raise ValueError(f"Неизвестная концовка: {ending}")

    output_func("")
    output_func("=" * 50)
    output_func(f"КОНЦОВКА: {ENDING_NAMES[ending].upper()}")
    output_func("=" * 50)
    output_func(ENDING_DESCRIPTIONS[ending])
    output_func("=" * 50)
