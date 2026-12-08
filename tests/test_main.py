import runpy
from pathlib import Path

import game.menu as menu_module
import main as main_module


def record_ending(events: list, received_state: object) -> str:
    """Записывает вызов определения концовки."""
    events.append(("determine_ending", received_state))
    return "good"


def test_main_completes_game_and_returns_to_menu(monkeypatch) -> None:
    """Проверяет полный цикл игры и возврат в главное меню."""
    actions = iter(["new_game", "exit"])
    state = object()
    events: list[tuple[str, object]] = []

    monkeypatch.setattr(
        main_module,
        "main_menu",
        lambda: next(actions),
    )
    monkeypatch.setattr(
        main_module,
        "run_story",
        lambda: state,
    )
    monkeypatch.setattr(
        main_module,
        "determine_ending",
        lambda received_state: record_ending(events, received_state),
    )
    monkeypatch.setattr(
        main_module,
        "display_ending",
        lambda ending: events.append(("display_ending", ending)),
    )
    monkeypatch.setattr(
        main_module,
        "complete_run",
        lambda ending: events.append(("complete_run", ending)),
    )

    main_module.main()

    assert events == [
        ("determine_ending", state),
        ("display_ending", "good"),
        ("complete_run", "good"),
    ]


def test_main_does_not_start_game_when_exiting(monkeypatch) -> None:
    """Проверяет, что выход из меню не запускает расследование."""
    monkeypatch.setattr(
        main_module,
        "main_menu",
        lambda: "exit",
    )
    monkeypatch.setattr(
        main_module,
        "run_story",
        lambda: (_ for _ in ()).throw(AssertionError("Расследование не должно запускаться")),
    )

    main_module.main()


def test_main_saves_each_completed_game(monkeypatch) -> None:
    """Проверяет сохранение результатов после каждого прохождения."""
    actions = iter(["new_game", "new_game", "exit"])
    saved_endings = []

    monkeypatch.setattr(
        main_module,
        "main_menu",
        lambda: next(actions),
    )
    monkeypatch.setattr(
        main_module,
        "run_story",
        lambda: object(),
    )
    monkeypatch.setattr(
        main_module,
        "determine_ending",
        lambda state: "neutral",
    )
    monkeypatch.setattr(
        main_module,
        "display_ending",
        lambda ending: None,
    )
    monkeypatch.setattr(
        main_module,
        "complete_run",
        lambda ending: saved_endings.append(ending),
    )

    main_module.main()

    assert saved_endings == ["neutral", "neutral"]


def test_main_entry_point(monkeypatch) -> None:
    """Проверяет запуск программы через точку входа."""
    monkeypatch.setattr(
        menu_module,
        "main_menu",
        lambda: "exit",
    )

    main_path = Path(__file__).resolve().parents[1] / "main.py"
    runpy.run_path(str(main_path), run_name="__main__")
