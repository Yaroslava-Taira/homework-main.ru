import math

def calculate_rectangle_area(width: float, height: float) -> float:
    """
    Вычисляет площадь прямоугольника по его ширине и высоте.


        width (float): Ширина прямоугольника.
        height (float): Высота прямоугольника.


        float: Площадь прямоугольника.
    """
    return width * height

def calculate_circle_area(radius: float) -> float:
    """
    Вычисляет площадь круга по его радиусу.


        radius (float): Радиус круга.


        float: Площадь круга.
    """
    return math.pi * (radius ** 2)

#  расчёт площади прямоугольника
rect_width = float(input("Введите ширину прямоугольника: "))
rect_height = float(input("Введите высоту прямоугольника: "))
rect_area = calculate_rectangle_area(rect_width, rect_height)
print(f"Площадь прямоугольника: {rect_area:.2f}")

# расчёт площади круга
circle_radius = float(input("\nВведите радиус круга: "))
circle_area = calculate_circle_area(circle_radius)
print(f"Площадь круга: {circle_area:.2f}")
# Введите ширину прямоугольника: 10
# Введите высоту прямоугольника: 3.2
# Площадь прямоугольника: 32.00
#
# Введите радиус круга: 5
# Площадь круга: 78.54