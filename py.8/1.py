"""Завдання 1. Безпечний калькулятор."""

import operator
import sys

OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def read_number(label: str) -> float:
    """Читає число та перетворює помилку на зрозуміле повідомлення."""
    raw_value = input(f"{label}: ").strip().replace(",", ".")
    try:
        return float(raw_value)
    except ValueError:
        raise ValueError(f"Помилка: {label} має бути числом.") from None


def calculate(a: float, b: float, operation: str) -> float:
    """Виконує операцію або викликає зрозумілу помилку."""
    if operation not in OPERATIONS:
        raise ValueError("Помилка: невідома операція. Доступні: +, -, *, /.")
    if operation == "/" and b == 0:
        raise ZeroDivisionError("Помилка: на нуль ділити не можна.")
    return OPERATIONS[operation](a, b)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    try:
        a = read_number("A")
        b = read_number("B")
        operation = input("Операція: ").strip()
        result = calculate(a, b, operation)
    except (ValueError, ZeroDivisionError) as error:
        print(error)
    else:
        print(f"Результат: {result}")


if __name__ == "__main__":
    main()
