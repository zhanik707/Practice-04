# Задание 2.1: Iterators and Generators

# 1. Создание своего итератора (Числа от 1 до n)
class MyNumbers:
    def __init__(self, limit):
        self.limit = limit
        self.n = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.n <= self.limit:
            x = self.n
            self.n += 1
            return x
        else:
            raise StopIteration

# 2. Создание генератора через yield (Квадраты чисел)
def square_generator(n):
    for i in range(1, n + 1):
        yield i ** 2

# Пример использования
print("Итератор MyNumbers:")
nums = MyNumbers(5)
for x in nums:
    print(x, end=" ")

print("\nГенератор квадратов:")
for val in square_generator(5):
    print(val, end=" ")