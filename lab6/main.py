import sys


ORDERS = (
    {"id": 1, "total": 1500.0, "status": "оплачен"},
    {"id": 2, "total": 2300.5, "status": "в обработке"},
    {"id": 3, "total": 780.0, "status": "отменён"},
    {"id": 4, "total": 4100.0, "status": "оплачен"},
)

# каррированные обёртки над встроенными функциями
MAP = lambda f: lambda xs: map(f, xs)
FILTER = lambda p: lambda xs: filter(p, xs)
FIRST = lambda xs: next(xs, None)

IDENTITY = lambda x: x
FIELD = lambda key: lambda record: record[key]


# уровень 2: функтор, применяет функцию только если значение есть
class OptionalBox:
    def __init__(self, value):
        self.value = value

    def map(self, f):
        return self if self.value is None else OptionalBox(f(self.value))


# f(x1)(x2)
DISCOUNT = lambda percent: lambda total: total * (100 - percent) / 100
SAFE = lambda f: lambda value: OptionalBox(value).map(f).value
FIND = lambda order_id: lambda orders: OptionalBox(
    FIRST(FILTER(lambda order: order["id"] == order_id)(orders))
)

# f(x1)(x2)(x3)
ORDER = lambda f: lambda order_id: lambda orders: FIND(order_id)(orders).map(f).value

# потоковый вывод
PRINT_LINES = lambda lines: sys.stdout.writelines(MAP(lambda line: f"{line}\n")(lines))

# x = f(x1): отложенные вычисления в кортеже под ключами
OPERATIONS = (
    ("totals", MAP(FIELD("total"))),
    ("discount", SAFE(DISCOUNT(10))),
    ("order", ORDER(IDENTITY)),
)

# вызов не по имени, а по ключу
CALL = lambda key: dict(OPERATIONS)[key]

# x(x2), x(x2)(x3)
print("Уровень 1. Суммы заказов")
PRINT_LINES(CALL("totals")(ORDERS))

print("\nУровень 2. OptionalBox, скидка 10%")
print("значение есть:", CALL("discount")(1500.0))
print("значения нет:", CALL("discount")(None))

print("\nУровень 3. Заказ по id")
print("заказ 2:", CALL("order")(2)(ORDERS))
print("заказ 99:", CALL("order")(99)(ORDERS))
