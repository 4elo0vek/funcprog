import sys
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
COMPOSE = lambda f: lambda g: lambda x: f(g(x))

# f(x1)(x2)(x3)
LINES1 = lambda label: lambda field: lambda students: MAP(
    lambda student: f"Имя: {student['name']}, {label}: {student[field]}"
)(students)

ABOVE = lambda field: lambda threshold: lambda students: FILTER(
    lambda student: student[field] > threshold
)(students)

MEAN = lambda total: lambda count: total / count if count else None
ADD = lambda field: lambda totals: lambda student: (totals[0] + student[field], totals[1] + 1)
APPLY_PAIR = lambda f: lambda pair: f(pair[0])(pair[1])

AVERAGE = lambda field: lambda select: lambda students: APPLY_PAIR(MEAN)(
    FOLD(ADD(field))((0, 0))(select(students))
)

# потоковый вывод
PRINT_LINES = lambda lines: sys.stdout.writelines(MAP(lambda line: line + "\n")(lines))

# x = f(x1)(x2)
GRADE_LINES = LINES1("Оценка")("grade")
ABOVE_FOUR = ABOVE("grade")(4.0)
ABOVE_FOUR_LINES = COMPOSE(GRADE_LINES)(ABOVE_FOUR)
AVERAGE_AGE_ABOVE_FOUR = AVERAGE("age")(ABOVE_FOUR)

# x(x3)
print("Уровень 1. Все студенты")
PRINT_LINES(GRADE_LINES(STUDENTS))
print("\nУровень 2. Оценка выше 4.0")
PRINT_LINES(ABOVE_FOUR_LINES(STUDENTS))
print("\nУровень 3. Средний возраст отобранных студентов", AVERAGE_AGE_ABOVE_FOUR(STUDENTS), sep="\n")
