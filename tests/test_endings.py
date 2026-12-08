import pytest

from game.endings import (
    ENDING_DESCRIPTIONS,
    determine_ending,
    display_ending,
)
from game.investigation import CLUES, InvestigationState
from game.results import ENDING_NAMES


def create_state(
    points=0,
    clue_count=0,
    flags=None,
):
    """Создаёт состояние расследования для проверки концовок."""

    state = InvestigationState()
    state.points = points
    state.found_clues = set(list(CLUES)[:clue_count])
    state.flags = set(flags or [])

    return state


def test_good_ending():
    state = create_state(
        points=25,
        clue_count=11,
        flags={
            "anna_matthew_connection",
            "matthew_confronted",
        },
    )

    assert determine_ending(state) == "good"


def test_neutral_ending():
    state = create_state(
        points=10,
        clue_count=7,
    )

    assert determine_ending(state) == "neutral"


def test_bad_ending_with_insufficient_points():
    state = create_state(
        points=9,
        clue_count=11,
        flags={
            "anna_matthew_connection",
            "matthew_confronted",
        },
    )

    assert determine_ending(state) == "bad"


def test_bad_ending_with_insufficient_clues():
    state = create_state(
        points=37,
        clue_count=6,
        flags={
            "anna_matthew_connection",
            "matthew_confronted",
        },
    )

    assert determine_ending(state) == "bad"


def test_good_ending_requires_anna_connection():
    state = create_state(
        points=37,
        clue_count=11,
        flags={"matthew_confronted"},
    )

    assert determine_ending(state) == "neutral"


def test_good_ending_requires_confrontation():
    state = create_state(
        points=37,
        clue_count=11,
        flags={"anna_matthew_connection"},
    )

    assert determine_ending(state) == "neutral"


def test_good_ending_requires_all_clues():
    state = create_state(
        points=37,
        clue_count=10,
        flags={
            "anna_matthew_connection",
            "matthew_confronted",
        },
    )

    assert determine_ending(state) == "neutral"


def test_good_ending_requires_25_points():
    state = create_state(
        points=24,
        clue_count=11,
        flags={
            "anna_matthew_connection",
            "matthew_confronted",
        },
    )

    assert determine_ending(state) == "neutral"


@pytest.mark.parametrize("ending", ["good", "neutral", "bad"])
def test_display_ending(ending):
    messages = []

    display_ending(ending, output_func=messages.append)

    output = "\n".join(messages)

    assert ENDING_NAMES[ending].upper() in output
    assert ENDING_DESCRIPTIONS[ending] in output


def test_display_unknown_ending_raises_value_error():
    with pytest.raises(ValueError):
        display_ending("unknown")
