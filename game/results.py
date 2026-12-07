
import json
from pathlib import Path
from typing import Any


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "results.json"

DEFAULT_RESULTS: dict[str, Any] = {
    "completed_runs": 0,
    "unlocked_endings": [],
}


def load_results() -> dict[str, Any]:
    """Загружает результаты завершённых прохождений."""
    if not DATA_FILE.exists():
        return DEFAULT_RESULTS.copy()

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            results = json.load(file)
    except (json.JSONDecodeError, OSError):
        return DEFAULT_RESULTS.copy()

    if not isinstance(results, dict):
        return DEFAULT_RESULTS.copy()

    completed_runs = results.get("completed_runs")
    unlocked_endings = results.get("unlocked_endings")

    if (
        not isinstance(completed_runs, int)
        or isinstance(completed_runs, bool)
        or completed_runs < 0
        or not isinstance(unlocked_endings, list)
        or not all(isinstance(ending, str) for ending in unlocked_endings)
    ):
        return DEFAULT_RESULTS.copy()

    return {
        "completed_runs": completed_runs,
        "unlocked_endings": unlocked_endings,
    }


def save_results(results: dict[str, Any]) -> None:
    """Сохраняет результаты в JSON-файл."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)


def display_results() -> None:
    """Показывает статистику завершённых прохождений."""
    results = load_results()

    ending_names = {
        "good": "Дело закрыто",
        "neutral": "Неполная правда",
        "bad": "Последняя статья",
    }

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
            name = ending_names.get(ending, ending)
            print(f"- {name}")

    print("=" * 40)
