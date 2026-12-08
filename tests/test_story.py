from game.dialogues import DIALOGUES
from game.story import run_story

EXPECTED_CLUES = {
    "jonathan_bank_documents",
    "jonathan_phone_records",
    "victoria_notes",
    "madison_old_object",
    "daniel_richard_conflict",
    "elizabeth_old_documents",
    "sarah_photographs",
    "north_house_archive",
    "anna_case_record",
    "matthew_articles",
    "matthew_contradiction_evidence",
}


def create_completed_story():
    """Проходит игру, выбирая первый вариант в каждом диалоге."""
    messages = []

    state = run_story(
        input_func=lambda _: "1",
        output_func=messages.append,
    )

    return state, messages


def test_story_returns_investigation_state():
    state, _ = create_completed_story()

    assert state is not None
    assert hasattr(state, "found_clues")
    assert hasattr(state, "flags")
    assert hasattr(state, "points")


def test_all_chapters_are_displayed():
    _, messages = create_completed_story()

    output = "\n".join(messages)

    for chapter in range(1, 6):
        assert f"ГЛАВА {chapter}." in output


def test_all_clues_are_found():
    state, _ = create_completed_story()

    assert state.found_clues == EXPECTED_CLUES


def test_all_dialogues_are_completed():
    state, _ = create_completed_story()

    assert state.completed_dialogues == set(DIALOGUES.keys())


def test_important_story_flags_are_granted():
    state, _ = create_completed_story()

    expected_flags = {
        "victoria_notes",
        "anna_identity",
        "north_house_link",
        "matthew_family_checked",
        "anna_matthew_connection",
        "matthew_contradiction",
    }

    assert expected_flags.issubset(state.flags)


def test_story_contains_all_five_chapters_in_order():
    _, messages = create_completed_story()

    output = "\n".join(messages)

    positions = [output.index(f"ГЛАВА {number}.") for number in range(1, 6)]

    assert positions == sorted(positions)


def test_story_awards_points():
    state, _ = create_completed_story()

    assert isinstance(state.points, int)
    assert state.points > 0


def test_story_displays_completion_message():
    _, messages = create_completed_story()

    output = "\n".join(messages)

    assert "РАССЛЕДОВАНИЕ ЗАВЕРШЕНО" in output
