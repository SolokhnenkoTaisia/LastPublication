
import pytest

from game.dialogues import DialogueResult
from game.investigation import (
    CLUES,
    InvestigationState,
)


def test_add_clue() -> None:
    state = InvestigationState()

    result = state.add_clue("jonathan_bank_documents")

    assert result is True
    assert "jonathan_bank_documents" in state.found_clues
    assert state.points == 2


def test_add_same_clue_twice() -> None:
    state = InvestigationState()

    state.add_clue("jonathan_bank_documents")
    result = state.add_clue("jonathan_bank_documents")

    assert result is False
    assert state.points == 2
    assert len(state.found_clues) == 1


def test_add_unknown_clue() -> None:
    state = InvestigationState()

    with pytest.raises(KeyError):
        state.add_clue("unknown_clue")


def test_clue_grants_flag() -> None:
    state = InvestigationState()

    state.add_clue("victoria_notes")

    assert state.has_flag("victoria_notes") is True


def test_add_information() -> None:
    state = InvestigationState()

    result = state.add_information("Мэттью знал о расследовании.")

    assert result is True
    assert "Мэттью знал о расследовании." in state.information


def test_add_same_information_twice() -> None:
    state = InvestigationState()

    state.add_information("Новая информация")
    result = state.add_information("Новая информация")

    assert result is False
    assert len(state.information) == 1


def test_add_flag() -> None:
    state = InvestigationState()

    result = state.add_flag("north_house_link")

    assert result is True
    assert state.has_flag("north_house_link") is True


def test_add_same_flag_twice() -> None:
    state = InvestigationState()

    state.add_flag("north_house_link")
    result = state.add_flag("north_house_link")

    assert result is False
    assert len(state.flags) == 1


def test_apply_dialogue_result() -> None:
    state = InvestigationState()
    result = DialogueResult(
        points=2,
        information="Мэттью интересовался делом.",
        granted_flag="matthew_knows_about_cases",
    )

    applied = state.apply_dialogue_result(
        "matthew_first_meeting",
        result,
    )

    assert applied is True
    assert state.points == 2
    assert "Мэттью интересовался делом." in state.information
    assert state.has_flag("matthew_knows_about_cases") is True
    assert "matthew_first_meeting" in state.completed_dialogues


def test_dialogue_result_without_information() -> None:
    state = InvestigationState()
    result = DialogueResult(
        points=1,
        information=None,
    )

    applied = state.apply_dialogue_result("test_dialogue", result)

    assert applied is True
    assert state.points == 1
    assert state.information == set()


def test_dialogue_result_cannot_be_applied_twice() -> None:
    state = InvestigationState()
    result = DialogueResult(
        points=3,
        information="Важная информация",
        granted_flag="test_flag",
    )

    state.apply_dialogue_result("test_dialogue", result)
    second_result = state.apply_dialogue_result("test_dialogue", result)

    assert second_result is False
    assert state.points == 3
    assert len(state.information) == 1
    assert len(state.flags) == 1


def test_get_found_clues() -> None:
    state = InvestigationState()

    state.add_clue("jonathan_bank_documents")
    state.add_clue("victoria_notes")

    clues = state.get_found_clues()

    assert len(clues) == 2
    assert all(clue.clue_id in state.found_clues for clue in clues)


def test_get_found_clues_by_chapter() -> None:
    state = InvestigationState()

    state.add_clue("jonathan_bank_documents")
    state.add_clue("victoria_notes")

    clues = state.get_found_clues(chapter=1)

    assert len(clues) == 1
    assert clues[0].clue_id == "jonathan_bank_documents"


def test_get_clue() -> None:
    state = InvestigationState()

    assert state.get_clue("jonathan_bank_documents") is None

    state.add_clue("jonathan_bank_documents")
    clue = state.get_clue("jonathan_bank_documents")

    assert clue is not None
    assert clue == CLUES["jonathan_bank_documents"]


def test_get_clue_from_another_chapter() -> None:
    state = InvestigationState()

    state.add_clue("victoria_notes")
    clue = state.get_clue("victoria_notes")

    assert clue is not None
    assert clue.chapter == 2
