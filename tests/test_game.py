
import json

import pytest

from game import results

from game import menu

@pytest.fixture
def temporary_results_file(tmp_path, monkeypatch):
    """Подменяет файл результатов временным."""
    file_path = tmp_path / "results.json"
    monkeypatch.setattr(results, "DATA_FILE", file_path)
    return file_path


def test_load_results_when_file_does_not_exist(temporary_results_file):
    assert results.load_results() == {
        "completed_runs": 0,
        "unlocked_endings": [],
    }


def test_save_and_load_results(temporary_results_file):
    expected = {
        "completed_runs": 2,
        "unlocked_endings": ["good", "neutral"],
    }

    results.save_results(expected)

    assert results.load_results() == expected


def test_load_results_with_invalid_json(temporary_results_file):
    temporary_results_file.write_text(
        "{invalid json",
        encoding="utf-8",
    )

    assert results.load_results() == {
        "completed_runs": 0,
        "unlocked_endings": [],
    }


def test_load_results_with_invalid_structure(temporary_results_file):
    temporary_results_file.write_text(
        json.dumps(["good", "bad"]),
        encoding="utf-8",
    )

    assert results.load_results() == {
        "completed_runs": 0,
        "unlocked_endings": [],
    }


@pytest.mark.parametrize(
    "data",
    [
        {"completed_runs": -1, "unlocked_endings": []},
        {"completed_runs": True, "unlocked_endings": []},
        {"completed_runs": "2", "unlocked_endings": []},
        {"completed_runs": 2, "unlocked_endings": "good"},
        {"completed_runs": 2, "unlocked_endings": ["unknown"]},
        {"completed_runs": 2, "unlocked_endings": [123]},
        {"completed_runs": 2},
        {"unlocked_endings": []},
    ],
)
def test_load_results_rejects_invalid_data(
    temporary_results_file,
    data,
):
    temporary_results_file.write_text(
        json.dumps(data),
        encoding="utf-8",
    )

    assert results.load_results() == {
        "completed_runs": 0,
        "unlocked_endings": [],
    }


def test_load_results_removes_duplicate_endings(temporary_results_file):
    temporary_results_file.write_text(
        json.dumps(
            {
                "completed_runs": 3,
                "unlocked_endings": ["good", "good", "bad"],
            }
        ),
        encoding="utf-8",
    )

    assert results.load_results() == {
        "completed_runs": 3,
        "unlocked_endings": ["good", "bad"],
    }


def test_load_results_rejects_unknown_ending(temporary_results_file):
    temporary_results_file.write_text(
        json.dumps(
            {
                "completed_runs": 1,
                "unlocked_endings": ["unknown"],
            }
        ),
        encoding="utf-8",
    )

    assert results.load_results() == {
        "completed_runs": 0,
        "unlocked_endings": [],
    }


def test_load_results_handles_read_error(
    temporary_results_file,
    monkeypatch,
):
    def raise_error(*args, **kwargs):
        raise OSError("Ошибка чтения")

    monkeypatch.setattr(
        results.Path,
        "open",
        raise_error,
    )

    assert results.load_results() == {
        "completed_runs": 0,
        "unlocked_endings": [],
    }


def test_complete_run_saves_ending(temporary_results_file):
    results.complete_run("good")

    assert results.load_results() == {
        "completed_runs": 1,
        "unlocked_endings": ["good"],
    }


def test_complete_run_preserves_previous_endings(temporary_results_file):
    results.complete_run("good")
    results.complete_run("neutral")

    assert results.load_results() == {
        "completed_runs": 2,
        "unlocked_endings": ["good", "neutral"],
    }


def test_complete_run_does_not_duplicate_ending(temporary_results_file):
    results.complete_run("good")
    results.complete_run("good")

    assert results.load_results() == {
        "completed_runs": 2,
        "unlocked_endings": ["good"],
    }


def test_complete_run_rejects_unknown_ending(temporary_results_file):
    with pytest.raises(ValueError):
        results.complete_run("unknown")


def test_display_results_without_endings(
    temporary_results_file,
    capsys,
):
    results.display_results()

    output = capsys.readouterr().out

    assert "Завершено прохождений: 0" in output
    assert "Пока нет полученных концовок." in output


def test_display_results_with_endings(
    temporary_results_file,
    capsys,
):
    results.complete_run("good")
    results.complete_run("bad")

    results.display_results()

    output = capsys.readouterr().out

    assert "Завершено прохождений: 2" in output
    assert "Дело закрыто" in output
    assert "Последняя статья" in output


def test_save_results_creates_parent_directory(tmp_path, monkeypatch):
    file_path = tmp_path / "new_folder" / "results.json"
    monkeypatch.setattr(results, "DATA_FILE", file_path)

    results.save_results(
        {
            "completed_runs": 1,
            "unlocked_endings": ["good"],
        }
    )

    assert file_path.exists()

def test_main_menu_new_game(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "1")

    assert menu.main_menu() == "new_game"

    output = capsys.readouterr().out
    assert "ПОСЛЕДНЯЯ ПУБЛИКАЦИЯ" in output


def test_main_menu_exit(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")

    assert menu.main_menu() == "exit"


def test_main_menu_invalid_input(monkeypatch, capsys):
    answers = iter(["abc", "1"])
    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(answers),
    )

    assert menu.main_menu() == "new_game"

    output = capsys.readouterr().out
    assert "Неверный ввод" in output


def test_main_menu_results(monkeypatch, capsys):
    answers = iter(["2", "3"])
    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(answers),
    )

    displayed = []
    monkeypatch.setattr(
        menu,
        "display_results",
        lambda: displayed.append(True),
    )

    assert menu.main_menu() == "exit"
    assert displayed == [True]

