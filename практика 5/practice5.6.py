import math

def calculate_distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Вычисляет расстояние между двумя точками на плоскости по их координатам."""
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

def calculate_triangle_area(a: float, b: float, c: float) -> float:
    """Вычисляет площадь треугольника по длинам трёх сторон по формуле Герона."""
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))

# Основная программа
x1, y1 = map(float, input("Введите координаты точки A (x1 y1): ").split())
x2, y2 = map(float, input("Введите координаты точки B (x2 y2): ").split())
x3, y3 = map(float, input("Введите координаты точки C (x3 y3): ").split())

# Вызываем calculate_distance три раза для нахождения длин сторон AB, BC и CA
ab = calculate_distance(x1, y1, x2, y2)
bc = calculate_distance(x2, y2, x3, y3)
ca = calculate_distance(x3, y3, x1, y1)

# Передаём найденные длины в calculate_triangle_area и выводим результат
area = calculate_triangle_area(ab, bc, ca)
print(f"Площадь треугольника ABC: {area:.2f}")
# Введите координаты точки A (x1 y1): -2 -1
# Введите координаты точки B (x2 y2): 4 -1
# Введите координаты точки C (x3 y3): 1 3.5
# Площадь треугольника ABC: 13.50