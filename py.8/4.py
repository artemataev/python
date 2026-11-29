"""Завдання 4. Надійна обробка файлу студентів."""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "students.txt"
OUTPUT_FILE = BASE_DIR / "report.txt"
MIN_GRADE = 0
MAX_GRADE = 100


def parse_student_line(line: str) -> tuple[str, int]:
    """Перевіряє один рядок і повертає пару (ім'я, бал)."""
    if ";" not in line:
        raise ValueError("немає роздільника «;»")

    parts = line.split(";")
    if len(parts) != 2:
        raise ValueError("неправильна кількість полів")

    name = parts[0].strip()
    grade_text = parts[1].strip()

    if not name:
        raise ValueError("не вказано прізвище та ім'я")

    try:
        grade = int(grade_text)
    except ValueError:
        raise ValueError("бал не є цілим числом") from None

    if not MIN_GRADE <= grade <= MAX_GRADE:
        raise ValueError(f"бал поза діапазоном {MIN_GRADE}..{MAX_GRADE}")

    return name, grade


def read_students(path: Path) -> tuple[list[tuple[str, int]], int]:
    """Читає файл, пропускає неправильні рядки та повертає статистику."""
    valid_students: list[tuple[str, int]] = []
    skipped_count = 0

    content = path.read_text(encoding="utf-8-sig")
    for line_number, raw_line in enumerate(content.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue

        try:
            student = parse_student_line(line)
        except ValueError as error:
            print(f"Рядок {line_number} пропущено: {error}.")
            skipped_count += 1
        else:
            valid_students.append(student)

    return valid_students, skipped_count


def write_report(path: Path, students: list[tuple[str, int]]) -> None:
    """Записує правильні записи у UTF-8, по одному в рядку."""
    content = "".join(f"{name};{grade}\n" for name, grade in students)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    try:
        students, skipped_count = read_students(INPUT_FILE)
    except FileNotFoundError:
        print(f"Помилка: файл {INPUT_FILE.name} не знайдено.")
        return
    except UnicodeDecodeError:
        print(f"Помилка: файл {INPUT_FILE.name} має бути у кодуванні UTF-8.")
        return

    students.sort(key=lambda student: student[1], reverse=True)
    write_report(OUTPUT_FILE, students)

    print(f"Правильних записів: {len(students)}")
    print(f"Пропущено: {skipped_count}")
    print(f"Створено {OUTPUT_FILE.name}")


if __name__ == "__main__":
    main()
