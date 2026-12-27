# Ввод координат первой и второй клеток
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())

# Ферзь ходит по вертикали (x1 == x2), горизонтали (y1 == y2) или диагонали
if x1 == x2 or y1 == y2 or abs(x1 - x2) == abs(y1 - y2):
    print("YES")
else:
    print("NO")
    # 2
    # 1
    # 3
    # 5
    # NO