import math
import random

# 1. Встроенные функции
numbers = [10, 20, 30, 40]
print(f"Min: {min(numbers)}, Max: {max(numbers)}, Abs: {abs(-50)}")

# 2. Модуль math
print(f"Pi: {math.pi}")
print(f"Корень из 64: {math.sqrt(64)}")
print(f"Округление вверх (3.1): {math.ceil(3.1)}")

# 3. Модуль random
choices = ["Apple", "Banana", "Cherry"]
print(f"Случайное число (1-100): {random.randint(1, 100)}")
print(f"Случайный выбор: {random.choice(choices)}")

# Перемешивание списка
random.shuffle(numbers)
print(f"Перемешанный список: {numbers}")