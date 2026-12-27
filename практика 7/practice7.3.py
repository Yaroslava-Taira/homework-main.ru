# Константы цен напитков
PRICE_COFFEE = 120
PRICE_TEA = 80
PRICE_JUICE = 100
PRICE_WATER = 50
PRICE_LEMONADE = 90

# Вывод меню кафе
print("========= МЕНЮ КАФЕ =========")
print(f"1. Кофе ☕     — {PRICE_COFFEE} руб.")
print(f"2. Чай 🍵      — {PRICE_TEA} руб.")
print(f"3. Сок 🧃      — {PRICE_JUICE} руб.")
print(f"4. Вода 💧     — {PRICE_WATER} руб.")
print(f"5. Лимонад 🥤  — {PRICE_LEMONADE} руб.")
print("=============================\n")

#  Выбор напитка по номеру или названию
choice = input("Введите номер напитка (1-5) или его название: ").strip().lower()

match choice:
    case "1" | "кофе":
        drink_name = "Кофе ☕"
        price = PRICE_COFFEE
    case "2" | "чай":
        drink_name = "Чай 🍵"
        price = PRICE_TEA
    case "3" | "сок":
        drink_name = "Сок 🧃"
        price = PRICE_JUICE
    case "4" | "вода":
        drink_name = "Вода 💧"
        price = PRICE_WATER
    case "5" | "лимонад":
        drink_name = "Лимонад 🥤"
        price = PRICE_LEMONADE
    case _:
        print("❌ Ошибка: такого напитка нет в меню.")
        drink_name = ""
        price = 0

# Продолжаем оформление, только если напиток выбран верно
if drink_name != "":
    #  Ввод количества порций
    portions_input = input("Введите количество порций: ").strip()

    if not portions_input.isdigit() or int(portions_input) <= 0:
        print("❌ Ошибка: количество порций должно быть целым положительным числом.")
    else:
        portions = int(portions_input)

        # Согласование слова "порция" (1 порция, 2-4 порции, 5+ порций)
        if 11 <= (portions % 100) <= 14:
            portion_word = "порций"
        elif portions % 10 == 1:
            portion_word = "порция"
        elif 2 <= (portions % 10) <= 4:
            portion_word = "порции"
        else:
            portion_word = "порций"

        #  ввод промокода на скидку
        promo = input("Введите промокод на скидку (или нажмите Enter, чтобы пропустить): ").strip().upper()

        match promo:
            case "SALE10" | "CAFE10":
                discount_percent = 10
                discount_info = "10% (промокод активирован)"
            case "SALE20" | "VIP20":
                discount_percent = 20
                discount_info = "20% (промокод активирован)"
            case "":
                discount_percent = 0
                discount_info = "нет"
            case _:
                discount_percent = 0
                discount_info = f"нет (код «{promo}» недействителен)"

        # расчёт итоговой суммы
        total_sum = price * portions
        discount_amount = total_sum * discount_percent / 100
        final_sum = total_sum - discount_amount

        #  вывод квитанции
        print("\n========== КВИТАНЦИЯ ==========")
        print(f"Напиток:       {drink_name}")
        print(f"Цена за шт.:   {price} руб.")
        print(f"Количество:    {portions} {portion_word}")
        print(f"Сумма:         {total_sum:.2f} руб.")
        print(f"Скидка:        {discount_info}")
        print("-" * 31)
        print(f"К ОПЛАТЕ:      {final_sum:.2f} руб.")
        print("===============================")
# ========= МЕНЮ КАФЕ =========
# 1. Кофе ☕     — 120 руб.
# 2. Чай 🍵      — 80 руб.
# 3. Сок 🧃      — 100 руб.
# 4. Вода 💧     — 50 руб.
# 5. Лимонад 🥤  — 90 руб.
# =============================
#
# Введите номер напитка (1-5) или его название: 5
# Введите количество порций: 3
# Введите промокод на скидку (или нажмите Enter, чтобы пропустить): SALE10
#
# ========== КВИТАНЦИЯ ==========
# Напиток:       Лимонад 🥤
# Цена за шт.:   90 руб.
# Количество:    3 порции
# Сумма:         270.00 руб.
# Скидка:        10% (промокод активирован)
# -------------------------------
# К ОПЛАТЕ:      243.00 руб.
# ===============================




