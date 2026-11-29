"""Завдання 1. Аналіз текстового файлу text.txt."""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "text.txt"


def read_text(path: Path) -> str:
    """Читає весь файл у кодуванні UTF-8."""
    return path.read_text(encoding="utf-8")


def count_words(text: str) -> int:
    """Повертає кількість слів, розділених будь-якими пробільними символами."""
    return len(text.split())


def find_longest_line(lines: list[str]) -> tuple[int, str] | None:
    """Повертає номер (з 1) і текст найдовшого рядка без символу нового рядка."""
    if not lines:
        return None

    longest_index = max(range(len(lines)), key=lambda index: len(lines[index]))
    return longest_index + 1, lines[longest_index]


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    try:
        text = read_text(INPUT_FILE)
    except FileNotFoundError:
        print(f"Помилка: файл {INPUT_FILE.name} не знайдено.")
        return
    except UnicodeDecodeError:
        print(f"Помилка: файл {INPUT_FILE.name} має бути у кодуванні UTF-8.")
        return

    # splitlines() відкидає символи завершення рядків, тому вони не
    # збільшують довжину найдовшого рядка.
    lines = text.splitlines()

    print(f"Рядків: {len(lines)}")
    print(f"Слів: {count_words(text)}")
    print(f"Символів: {len(text)}")

    longest = find_longest_line(lines)
    if longest is None:
        print("Найдовший рядок: файл порожній")
        return

    line_number, line_text = longest
    print(f"Найдовший рядок: №{line_number}, {len(line_text)} символів")
    print(f"Текст: {line_text}")


if __name__ == "__main__":
    main()
