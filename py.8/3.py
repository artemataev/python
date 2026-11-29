"""Завдання 3. Безпечний пошук у списку та словнику."""

import sys

STUDENTS = ["Anna", "Ivan", "Olha", "Petro"]
GRADES = {
    "Python": 11,
    "Math": 10,
    "History": 9,
    "English": 12,
}


def find_student(raw_index: str) -> str:
    """Шукає учня за індексом списку."""
    try:
        index = int(raw_index)
    except ValueError:
        raise ValueError("Помилка: індекс має бути цілим числом.") from None

    try:
        return STUDENTS[index]
    except IndexError:
        raise IndexError("Помилка: учня з таким індексом немає.") from None


def find_grade(subject: str) -> int:
    """Шукає оцінку за назвою предмета."""
    try:
        return GRADES[subject]
    except KeyError:
        raise KeyError(f"Помилка: предмета «{subject}» немає у словнику.") from None


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    choice = input("1 - учень, 2 - предмет: ").strip()

    if choice == "1":
        raw_index = input("Індекс: ").strip()
        try:
            student = find_student(raw_index)
        except (ValueError, IndexError) as error:
            print(error)
        else:
            print(f"Учень: {student}")

    elif choice == "2":
        subject = input("Предмет: ").strip()
        try:
            grade = find_grade(subject)
        except KeyError as error:
            print(error.args[0])
        else:
            print(f"Оцінка: {grade}")

    else:
        print("Помилка: невідомий пункт меню. Оберіть 1 або 2.")


if __name__ == "__main__":
    main()
