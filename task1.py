from pulp import LpProblem, LpMaximize, LpVariable, value

# Створення задачі оптимізації
model = LpProblem("Drink_Production_Optimization", LpMaximize)

# Змінні
lemonade = LpVariable("Lemonade", lowBound=0, cat="Integer")
juice = LpVariable("Fruit_Juice", lowBound=0, cat="Integer")

# Цільова функція
model += lemonade + juice, "Maximize_total_drinks"

# Обмеження ресурсів
model += 2 * lemonade + 1 * juice <= 100  # вода
model += lemonade <= 50                   # цукор
model += lemonade <= 30                   # лимонний сік
model += 2 * juice <= 40                  # фруктове пюре

# Розв'язання
model.solve()

# Результати
print("Оптимальний план виробництва:")
print("Лимонад:", value(lemonade))
print("Фруктовий сік:", value(juice))
print("Загальна кількість:", value(model.objective))
