num1 = int(input("Введите первое число: "))
num2 = int(input("Введите второе число: "))

result = num1 + num2
print("Сумма:", result)
# вывод: Введите первое число: 5
# Введите второе число: 10
# Сумма: 15

num1 = int(input("Введите первое число: "))
num2 = int(input("Введите второе число: "))

result = num1 + num2
print("Сумма:", result)
# ValueError: invalid literal for int() with base 10: '5.5'

try:
    num1 = int(input("Введите первое число: "))
    num2 = int(input("Введите второе число: "))
    print("Сумма:", num1 + num2)
except ValueError:
    print("Ошибка! Нужно вводить только целые числа.")
    # вышла ошибка