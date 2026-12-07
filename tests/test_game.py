
import json

from game import menu, results


def test_load_results_when_file_does_not_exist(tmp_path, monkeypatch):
    """Проверяет загрузку результатов, если файла ещё нет."""
    monkeypatch.setattr(results, "DATA_FILE", tmp_path / "results.json")

    data = results.load_results()

    assert data == {
        "completed_runs": 0,
        "unlocked_endings": [],
    }


def test_save_and_load_results(tmp_path, monkeypatch):
    """Проверяет сохранение и повторную загрузку результатов."""
    file_path = tmp_path / "results.json"
    monkeypatch.setattr(results, "DATA_FILE", file_path)

    data = {
        "completed_runs": 2,
        "unlocked_endings": ["good", "neutral"],
    }

    results.save_results(data)

    assert results.load_results() == data


def test_load_results_with_invalid_json(tmp_path, monkeypatch):
    """Проверяет обработку повреждённого JSON."""
    file_path = tmp_path / "results.json"
    file_path.write_text("{invalid json", encoding="utf-8")

    monkeypatch.setattr(results, "DATA_FILE", file_path)

    data = results.load_results()

    assert data == results.DEFAULT_RESULTS


def test_load_results_with_invalid_structure(tmp_path, monkeypatch):
    """Проверяет обработку неправильной структуры данных."""
    file_path = tmp_path / "results.json"
    file_path.write_text(
        json.dumps({"completed_runs": -1, "unlocked_endings": []}),
        encoding="utf-8",
    )

    monkeypatch.setattr(results, "DATA_FILE", file_path)

    data = results.load_results()

    assert data == results.DEFAULT_RESULTS


def test_main_menu_new_game(monkeypatch):
    """Проверяет выбор новой игры."""
    monkeypatch.setattr("builtins.input", lambda _: "1")

    assert menu.main_menu() == "new_game"


def test_main_menu_exit(monkeypatch):
    """Проверяет выход из меню."""
    monkeypatch.setattr("builtins.input", lambda _: "3")

    assert menu.main_menu() == "exit"


def test_main_menu_invalid_input(monkeypatch, capsys):
    """Проверяет обработку неправильного ввода."""
    answers = iter(["abc", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    assert menu.main_menu() == "exit"

    captured = capsys.readouterr()
    assert "Неверный ввод" in captured.out


def test_main_menu_results(monkeypatch):
    """Проверяет просмотр результатов и возврат в меню."""
    answers = iter(["2", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    displayed = []
    monkeypatch.setattr(
        menu,
        "display_results",
        lambda: displayed.append(True),
    )

    assert menu.main_menu() == "exit"
    assert displayed == [True]
