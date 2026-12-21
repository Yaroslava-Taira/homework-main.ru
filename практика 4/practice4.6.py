import math

x = float(input("Введите число градусов x: "))
r = math.radians(x)

result = math.sin(r) + math.cos(r) + math.tan(r) ** 2
print("Результат: ", result)
# Введите число градусов x: 68
# Результат:  7.427845379936882