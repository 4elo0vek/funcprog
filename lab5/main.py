from functools import reduce


STUDENTS = (
    {"name": "Анна", "age": 20, "grade": 4.5},
    {"name": "Борис", "age": 22, "grade": 3.8},
    {"name": "Виктор", "age": 19, "grade": 4.2},
    {"name": "Галина", "age": 21, "grade": 4.9},
    {"name": "Дмитрий", "age": 23, "grade": 3.5},
)

# каррированные обёртки над встроенными функциями
MAP = lambda f: lambda xs: map(f, xs)
FILTER = lambda p: lambda xs: filter(p, xs)
FOLD = lambda f: lambda init: lambda xs: reduce(lambda acc, x: f(acc)(x), xs, init)

# уровень 1
GRADE_LINES = MAP(lambda student: f"Имя: {student['name']}, Оценка: {student['grade']}")

# уровень 2
ABOVE_FOUR = FILTER(lambda student: student["grade"] > 4.0)

# уровень 3
MEAN = lambda total: lambda count: total / count if count else None
ADD_AGE = lambda totals: lambda student: (totals[0] + student["age"], totals[1] + 1)
APPLY_PAIR = lambda f: lambda pair: f(pair[0])(pair[1])

AVERAGE_AGE_ABOVE_FOUR = lambda students: lambda: APPLY_PAIR(MEAN)(
    FOLD(ADD_AGE)((0, 0))(ABOVE_FOUR(students))
)


print("Уровень 1. Все студенты", *GRADE_LINES(STUDENTS), sep="\n")
print("\nУровень 2. Оценка выше 4.0", *GRADE_LINES(ABOVE_FOUR(STUDENTS)), sep="\n")
print("\nУровень 3. Средний возраст отобранных студентов", AVERAGE_AGE_ABOVE_FOUR(STUDENTS)(), sep="\n")