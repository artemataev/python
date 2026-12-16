class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"


class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"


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
        for existing in self.students:
            if existing.name.strip().lower() == student.name.strip().lower():
                return False
        self.students.append(student)
        return True

    def remove_student(self, name):
        key = name.strip().lower()
        for student in self.students:
            if student.name.strip().lower() == key:
                self.students.remove(student)
                return True
        return False

    def show_students(self):
        print(f"Курс: {self.title}")
        print(self.teacher.info())
        if not self.students:
            print("Студенти: немає")
            return
        print("Студенти:")
        for number, student in enumerate(self.students, start=1):
            print(f"{number}. {student.name} — {student.group}")


teacher = Teacher("Olena Kovalenko", "Python")
course = Course("Python", teacher)

students = [
    Student("Anna Ivanenko", "IT-10"),
    Student("Ivan Petrenko", "IT-11"),
    Student("Olha Shevchenko", "IT-12"),
    Student("Maksym Bondar", "IT-10"),
]

print("Додавання студентів:")
for student in students:
    print(student.name, "—", course.add_student(student))

duplicate = Student("Anna Ivanenko", "IT-10")
print("Повтор Anna Ivanenko —", course.add_student(duplicate))
print("Видалення Ivan Petrenko —", course.remove_student("Ivan Petrenko"))
print()
course.show_students()
