import random
import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi

# Функція
def f(x):
    return x ** 2

# Межі інтегрування
a, b = 0, 2

# ---------- МЕТОД МОНТЕ-КАРЛО (середнє значення) ----------
def monte_carlo_integral(f, a, b, n=1_000_000):
    total = 0
    for _ in range(n):
        x = random.uniform(a, b)
        total += f(x)
    return (b - a) * total / n

mc_result = monte_carlo_integral(f, a, b)
print("Інтеграл (Монте-Карло):", mc_result)

# ---------- ПЕРЕВІРКА ЧЕРЕЗ QUAD ----------
exact_result, error = spi.quad(f, a, b)
print("Інтеграл (quad):", exact_result)
print("Оцінка похибки:", error)
print("Абсолютна похибка:", abs(mc_result - exact_result))

# ---------- МОНТЕ-КАРЛО ДЛЯ ВІЗУАЛІЗАЦІЇ ----------
N = 10000
x_rand = np.random.uniform(a, b, N)
y_rand = np.random.uniform(0, f(b), N)

points_under_curve = y_rand <= f(x_rand)

area_rectangle = (b - a) * f(b)
integral_mc_visual = area_rectangle * np.mean(points_under_curve)

print("Монте-Карло (через точки):", integral_mc_visual)

# ---------- ГРАФІК ----------
x = np.linspace(a, b, 400)
y = f(x)

plt.figure(figsize=(8, 5))
plt.plot(x, y, 'r', label='f(x) = x²')

plt.scatter(
    x_rand[points_under_curve],
    y_rand[points_under_curve],
    s=1,
    alpha=0.3,
    label='Точки під кривою'
)

plt.scatter(
    x_rand[~points_under_curve],
    y_rand[~points_under_curve],
    s=1,
    alpha=0.3,
    label='Точки над кривою'
)

plt.title('Метод Монте-Карло для обчислення інтеграла')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid()
plt.show()