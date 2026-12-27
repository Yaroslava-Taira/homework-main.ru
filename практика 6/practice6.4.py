# Ввод координат первой и второй клеток
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())

# Слон ходит по диагонали: сдвиг по горизонтали равен сдвигу по вертикали
if abs(x1 - x2) == abs(y1 - y2):
    print("YES")
else:
    print("NO")
    # 5
    # 8
    # 3
    # 1
    # NO