import matplotlib.pyplot as plt
import numpy as np
from scipy import integrate


# Визначення функції та межі інтегрування
def f(x):
    return x**2


def monte_carlo_integration(func, a, b, number_of_iterations):
    x_random = np.random.uniform(
        a, b, number_of_iterations
    )  # вибираємо x випадковим чином

    y_values = func(
        x_random
    )  # рахуємо y для кожного x. Можемо це робити таким чином бо функція векторизована

    return (b - a) * np.mean(y_values)


a = 0  # Нижня межа
b = 2  # Верхня межа

# Створення діапазону значень для x
x = np.linspace(-0.5, 2.5, 400)
y = f(x)

# Створення графіка
fig, ax = plt.subplots()

# Малювання функції
ax.plot(x, y, "r", linewidth=2)

# Заповнення області під кривою
ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color="gray", alpha=0.3)

# Налаштування графіка
ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.1])  # type: ignore
ax.set_xlabel("x")
ax.set_ylabel("f(x)")

# Додавання меж інтегрування та назви графіка
ax.axvline(x=a, color="gray", linestyle="--")
ax.axvline(x=b, color="gray", linestyle="--")
ax.set_title("Графік інтегрування f(x) = x^2 від " + str(a) + " до " + str(b))
plt.grid()
plt.show()

result, error = integrate.quad(f, a, b)
print(f"Значення інтегралу обрахованого функцією quad: {result}, з похибкою: {error}")

for n in [10, 100, 1000, 10000, 100000, 1000000]:
    monte_carlo_result = monte_carlo_integration(f, a, b, n)
    print(
        f"Значення інтегралу обрахованого методом Монте-Карло з {n} ітераціями: {monte_carlo_result}"
    )
