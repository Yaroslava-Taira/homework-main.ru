class Zombie:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def bite(self, damage):
        self.hp -= damage
        return self.hp

# Создание объекта
butcher = Zombie("Мясник", 100)

# Считывание урона с клавиатуры и вызов метода
bite_damage = int(input("Введите силу укуса: "))
remaining_hp = butcher.bite(bite_damage)

print(f"Остаток здоровья: {remaining_hp}")
# Введите силу укуса: 53
# Остаток здоровья: 47