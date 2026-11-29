"""Завдання 2. Пошук фрагмента у файлі text.txt без урахування регістру."""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "text.txt"


def find_matches(lines: list[str], fragment: str) -> list[tuple[int, str]]:
    """Повертає пари (номер рядка, текст) для всіх збігів."""
    needle = fragment.casefold()
    return [
        (line_number, line)
        for line_number, line in enumerate(lines, start=1)
        if needle in line.casefold()
    ]


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    try:
        text = INPUT_FILE.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"Помилка: файл {INPUT_FILE.name} не знайдено.")
        return
    except UnicodeDecodeError:
        print(f"Помилка: файл {INPUT_FILE.name} має бути у кодуванні UTF-8.")
        return

    fragment = input("Фрагмент: ").strip()
    if not fragment:
        print("Помилка: фрагмент пошуку не може бути порожнім.")
        return

    matches = find_matches(text.splitlines(), fragment)
    if not matches:
        print(f"Збігів для «{fragment}» не знайдено.")
        return

    for line_number, line in matches:
        print(f"{line_number}: {line}")


if __name__ == "__main__":
    main()
