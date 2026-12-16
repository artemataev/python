DATA_FILE = "course_data.txt"


class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"


class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group
        self.grades = []

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"

    def add_grade(self, grade):
        if isinstance(grade, bool) or not isinstance(grade, int):
            return False
        if grade < 1 or grade > 12:
            return False
        self.grades.append(grade)
        return True

    def average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"


class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        if self.find_student(student.name) is not None:
            return False
        self.students.append(student)
        return True

    def remove_student(self, name):
        student = self.find_student(name)
        if student is None:
            return False
        self.students.remove(student)
        return True

    def find_student(self, name):
        key = name.strip().lower()
        for student in self.students:
            if student.name.strip().lower() == key:
                return student
        return None

    def add_grade_to_student(self, name, grade):
        student = self.find_student(name)
        if student is None:
            return "not_found"
        if not student.add_grade(grade):
            return "invalid"
        return "ok"

    def show_students(self):
        print(f"Курс: {self.title}")
        print(self.teacher.info())
        if not self.students:
            print("Студенти: немає")
            return
        print("Студенти:")
        for number, student in enumerate(self.students, start=1):
            print(f"{number}. {student.info()}")

    def show_rating(self):
        if not self.students:
            print("Студентів немає.")
            return
        rating = sorted(
            self.students,
            key=lambda student: (-student.average(), student.name.lower()),
        )
        print("Рейтинг:")
        for number, student in enumerate(rating, start=1):
            print(f"{number}. {student.name} — {student.average():.2f}")


def load_course(course, filename=DATA_FILE):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("Файл course_data.txt не знайдено. Починаємо з порожнім списком.")
        return
    except UnicodeDecodeError:
        print("Помилка: файл course_data.txt має неправильне кодування.")
        return
    except OSError as error:
        print(f"Не вдалося прочитати файл: {error}")
        return

    for number, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        if not line:
            continue

        parts = line.split(";")
        if len(parts) != 3:
            print(f"Попередження: рядок {number} має неправильний формат.")
            continue

        name = parts[0].strip()
        group = parts[1].strip()
        grades_text = parts[2].strip()
        if not name or not group:
            print(f"Попередження: рядок {number} без ПІБ або групи.")
            continue

        grades = []
        valid = True
        if grades_text:
            for value in grades_text.split(","):
                try:
                    grade = int(value.strip())
                except ValueError:
                    valid = False
                    break
                if grade < 1 or grade > 12:
                    valid = False
                    break
                grades.append(grade)

        if not valid:
            print(f"Попередження: рядок {number} містить неправильну оцінку.")
            continue

        if course.find_student(name) is not None:
            print(f"Попередження: рядок {number} — студент {name} уже є.")
            continue

        student = Student(name, group)
        for grade in grades:
            student.add_grade(grade)
        course.add_student(student)

    print(f"Дані з {filename} завантажено.")


def save_course(course, filename=DATA_FILE):
    try:
        with open(filename, "w", encoding="utf-8", newline="\n") as file:
            for student in course.students:
                grades = ",".join(str(grade) for grade in student.grades)
                file.write(f"{student.name};{student.group};{grades}\n")
    except OSError as error:
        print(f"Не вдалося зберегти файл: {error}")
        return False
    return True


def print_menu():
    print("\nМеню:")
    print("1 — показати курс")
    print("2 — додати студента")
    print("3 — видалити студента")
    print("4 — знайти студента")
    print("5 — виставити оцінку")
    print("6 — показати рейтинг")
    print("7 — зберегти дані")
    print("0 — вихід")


def main():
    teacher = Teacher("Olena Kovalenko", "Python")
    course = Course("Python", teacher)
    load_course(course)

    while True:
        print_menu()
        choice = input("Оберіть пункт: ").strip()

        if choice == "1":
            course.show_students()

        elif choice == "2":
            name = input("ПІБ студента: ").strip()
            group = input("Група: ").strip()
            if not name or not group:
                print("ПІБ і група не можуть бути порожніми.")
                continue
            student = Student(name, group)
            if course.add_student(student):
                print(f"Студента {name} додано.")
            else:
                print(f"Студент {name} уже є на курсі.")

        elif choice == "3":
            name = input("ПІБ студента для видалення: ").strip()
            if not name:
                print("ПІБ не може бути порожнім.")
            elif course.remove_student(name):
                print(f"Студента {name} видалено.")
            else:
                print("Студента не знайдено.")

        elif choice == "4":
            name = input("ПІБ для пошуку: ").strip()
            student = course.find_student(name)
            if student is None:
                print("Студента не знайдено.")
            else:
                print(student.info())
                grades = ", ".join(str(grade) for grade in student.grades)
                print(f"Оцінки: {grades if grades else 'немає'}")
                print(f"Середній бал: {student.average():.2f}")

        elif choice == "5":
            name = input("ПІБ студента: ").strip()
            grade_text = input("Оцінка (1–12): ").strip()
            try:
                grade = int(grade_text)
            except ValueError:
                print("Помилка: оцінка має бути цілим числом від 1 до 12.")
                continue
            result = course.add_grade_to_student(name, grade)
            if result == "ok":
                print("Оцінку виставлено.")
            elif result == "not_found":
                print("Студента не знайдено.")
            else:
                print("Помилка: оцінка має бути від 1 до 12.")

        elif choice == "6":
            course.show_rating()

        elif choice == "7":
            if save_course(course):
                print("Дані збережено.")

        elif choice == "0":
            print("Вихід з програми.")
            break

        else:
            print("Неправильний пункт меню. Спробуйте ще раз.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nВихід з програми.")
