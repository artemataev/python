"""Завдання 4. Звіт за журналом оцінок grades.csv."""

import sys
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "grades.csv"
OUTPUT_FILE = BASE_DIR / "report.txt"


def read_records(path: Path) -> list[tuple[str, str, float]]:
    """Читає записи «name;subject;grade» з файлу UTF-8."""
    records: list[tuple[str, str, float]] = []

    for line_number, raw_line in enumerate(
        path.read_text(encoding="utf-8").splitlines(), start=1
    ):
        line = raw_line.strip()
        if not line:
            continue

        parts = line.split(";")
        if len(parts) != 3:
            print(f"Попередження: рядок {line_number} пропущено (очікується name;subject;grade).")
            continue

        name, subject, grade_text = (part.strip() for part in parts)
        if not name or not subject:
            print(f"Попередження: рядок {line_number} пропущено (порожнє ім'я або предмет).")
            continue

        try:
            grade = float(grade_text.replace(",", "."))
        except ValueError:
            print(f"Попередження: рядок {line_number} пропущено (оцінка не є числом).")
            continue

        records.append((name, subject, grade))

    return records


def build_statistics(
    records: list[tuple[str, str, float]],
) -> list[dict[str, str | int | float]]:
    """Групує оцінки за учнями та обчислює кількість і середній бал."""
    grades_by_student: dict[str, list[float]] = defaultdict(list)

    for name, _subject, grade in records:
        grades_by_student[name].append(grade)

    statistics = [
        {
            "name": name,
            "count": len(grades),
            "average": sum(grades) / len(grades),
        }
        for name, grades in grades_by_student.items()
    ]

    # За спаданням середнього балу; за рівних балів — за іменем.
    statistics.sort(key=lambda item: (-float(item["average"]), str(item["name"]).casefold()))
    return statistics


def find_best(statistics: list[dict[str, str | int | float]]) -> tuple[list[str], float] | None:
    """Повертає всіх учнів з найвищим середнім балом."""
    if not statistics:
        return None

    best_average = float(statistics[0]["average"])
    best_names = [
        str(item["name"])
        for item in statistics
        if abs(float(item["average"]) - best_average) < 1e-9
    ]
    return best_names, best_average


def build_report(statistics: list[dict[str, str | int | float]]) -> str:
    """Формує текст повного звіту."""
    if not statistics:
        return "Немає даних для звіту.\nНайкращий результат: немає даних\n"

    lines = [
        f"{item['name']} — оцінок: {item['count']} — "
        f"середній: {float(item['average']):.2f}"
        for item in statistics
    ]

    best = find_best(statistics)
    assert best is not None
    best_names, best_average = best

    lines.append("Найкращий результат:")
    lines.append(f"{' та '.join(best_names)} — {best_average:.2f}")
    return "\n".join(lines) + "\n"


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    try:
        records = read_records(INPUT_FILE)
    except FileNotFoundError:
        print(f"Помилка: файл {INPUT_FILE.name} не знайдено.")
        return
    except UnicodeDecodeError:
        print(f"Помилка: файл {INPUT_FILE.name} має бути у кодуванні UTF-8.")
        return

    report = build_report(build_statistics(records))
    OUTPUT_FILE.write_text(report, encoding="utf-8")
    print(f"Звіт записано у {OUTPUT_FILE.name}:")
    print(report, end="")


if __name__ == "__main__":
    main()
