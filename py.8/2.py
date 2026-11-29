
import sys

MIN_GRADE = 1
MAX_GRADE = 12


def parse_grade(raw_value: str) -> int:
    
    try:
        grade = int(raw_value)
    except ValueError:
        raise ValueError("Помилка: потрібно ввести ціле число.") from None

    if not MIN_GRADE <= grade <= MAX_GRADE:
        raise ValueError(
            f"Помилка: оцінка повинна бути від {MIN_GRADE} до {MAX_GRADE}."
        )

    return grade


def input_grade() -> int:
    
    while True:
        raw_value = input("Оцінка: ").strip()
        try:
            return parse_grade(raw_value)
        except ValueError as error:
            print(error)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    grade = input_grade()
    print(f"Прийнято: {grade}")


if __name__ == "__main__":
    main()
