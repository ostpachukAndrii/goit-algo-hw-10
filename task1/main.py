from pulp import LpMaximize, LpProblem, LpVariable, LpStatus, value

# Створення моделі
model = LpProblem(name="beverage-production", sense=LpMaximize)

# Змінні рішення (кількість продуктів для виробництва)
x1 = LpVariable(name="Lemonade", lowBound=0)
x2 = LpVariable(name="Fruit_Juice", lowBound=0)

# Цільова функція: максимізувати загальну кількість продуктів
model += x1 + x2, "Total_Products"

# Обмеження ресурсів
model += 2 * x1 + 1 * x2 <= 100, "Water_Constraint"
model += 1 * x1 <= 50, "Sugar_Constraint"
model += 1 * x1 <= 30, "Lemon_Juice_Constraint"
model += 2 * x2 <= 40, "Fruit_Puree_Constraint"

# Розв'язання задачі
model.solve()

# Отримання значень змінних
lemonade = value(x1) or 0
fruit_juice = value(x2) or 0

# Виведення результатів
print(f"Статус розв'язку: {LpStatus[model.status]}")
print("\nОптимальна кількість продуктів:")
print(f"Лимонад: {lemonade} од.")
print(f"Фруктовий сік: {fruit_juice} од.")
print(
    f"\nЗагальна кількість вироблених продуктів: {value(model.objective)} од."
)  # noqa: E501

# Перевірка використання ресурсів
print("\nВикористання ресурсів:")
print(f"Вода: {2 * lemonade + 1 * fruit_juice} / 100 од.")  # type: ignore
print(f"Цукор: {1 * lemonade} / 50 од.")
print(f"Лимонний сік: {1 * lemonade} / 30 од.")
print(f"Фруктове пюре: {2 * fruit_juice} / 40 од.")
