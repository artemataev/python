"""Завдання 3. Відбір і сортування результатів студентів."""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "students.txt"
OUTPUT_FILE = BASE_DIR / "result.txt"
MIN_GRADE = 80


def read_students(path: Path) -> list[tuple[str, int]]:
    """Читає записи «Прізвище Ім'я;Бал» з файлу UTF-8."""
    students: list[tuple[str, int]] = []

    for line_number, raw_line in enumerate(
        path.read_text(encoding="utf-8").splitlines(), start=1
    ):
        line = raw_line.strip()
        if not line:
            continue

        parts = line.split(";")
        if len(parts) != 2:
            print(f"Попередження: рядок {line_number} пропущено (очікується name;score).")
            continue

        name = parts[0].strip()
        score_text = parts[1].strip()

        try:
            score = int(score_text)
        except ValueError:
            print(f"Попередження: рядок {line_number} пропущено (бал не є числом).")
            continue

        if not name:
            print(f"Попередження: рядок {line_number} пропущено (порожнє ім'я).")
            continue

        students.append((name, score))

    return students


def select_and_sort(
    students: list[tuple[str, int]], min_grade: int = MIN_GRADE
) -> list[tuple[str, int]]:
    """Залишає студентів з балом більше min_grade та сортує за спадінням бала."""
    selected = [student for student in students if student[1] > min_grade]
    return sorted(selected, key=lambda student: student[1], reverse=True)


def write_result(path: Path, students: list[tuple[str, int]]) -> None:
    """Записує результат у UTF-8, по одному студенту в рядку."""
    content = "".join(f"{name};{score}\n" for name, score in students)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    try:
        students = read_students(INPUT_FILE)
    except FileNotFoundError:
        print(f"Помилка: файл {INPUT_FILE.name} не знайдено.")
        return
    except UnicodeDecodeError:
        print(f"Помилка: файл {INPUT_FILE.name} має бути у кодуванні UTF-8.")
        return

    result = select_and_sort(students)
    write_result(OUTPUT_FILE, result)

    if not result:
        print(f"Студентів з балом більше {MIN_GRADE} не знайдено.")
    else:
        print(f"Результат записано у {OUTPUT_FILE.name}:")
        for name, score in result:
            print(f"{name};{score}")


if __name__ == "__main__":
    main()
