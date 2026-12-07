
import json
from pathlib import Path
from typing import Any


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "results.json"

DEFAULT_RESULTS: dict[str, Any] = {
    "completed_runs": 0,
    "unlocked_endings": [],
}

ENDING_NAMES = {
    "good": "Дело закрыто",
    "neutral": "Неполная правда",
    "bad": "Последняя статья",
}


def load_results() -> dict[str, Any]:
    """Загружает результаты завершённых прохождений."""
    if not DATA_FILE.exists():
        return {
            "completed_runs": 0,
            "unlocked_endings": [],
        }

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            results = json.load(file)
    except (json.JSONDecodeError, OSError):
        return {
            "completed_runs": 0,
            "unlocked_endings": [],
        }

    if not isinstance(results, dict):
        return {
            "completed_runs": 0,
            "unlocked_endings": [],
        }

    completed_runs = results.get("completed_runs")
    unlocked_endings = results.get("unlocked_endings")

    if (
        not isinstance(completed_runs, int)
        or isinstance(completed_runs, bool)
        or completed_runs < 0
        or not isinstance(unlocked_endings, list)
        or not all(
            isinstance(ending, str) and ending in ENDING_NAMES
            for ending in unlocked_endings
        )
    ):
        return {
            "completed_runs": 0,
            "unlocked_endings": [],
        }

    return {
        "completed_runs": completed_runs,
        "unlocked_endings": list(dict.fromkeys(unlocked_endings)),
    }


def save_results(results: dict[str, Any]) -> None:
    """Сохраняет результаты в JSON-файл."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)


def complete_run(ending: str) -> None:
    """Сохраняет завершённое прохождение и полученную концовку."""
    if ending not in ENDING_NAMES:
        raise ValueError(f"Неизвестная концовка: {ending}")

    results = load_results()
    results["completed_runs"] += 1

    if ending not in results["unlocked_endings"]:
        results["unlocked_endings"].append(ending)

    save_results(results)


def display_results() -> None:
    """Показывает статистику завершённых прохождений."""
    results = load_results()

    print("\n" + "=" * 40)
    print("              РЕЗУЛЬТАТЫ")
    print("=" * 40)

    print(f"Завершено прохождений: {results['completed_runs']}")
    print("\nПолученные концовки:")

    unlocked_endings = results["unlocked_endings"]

    if not unlocked_endings:
        print("Пока нет полученных концовок.")
    else:
        for ending in unlocked_endings:
            print(f"- {ENDING_NAMES[ending]}")

    print("=" * 40)

