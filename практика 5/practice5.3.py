# Актуальный курс доллара
USD_TO_RUB = 81.9040
def convert_usd_to_rub(amount_usd: float) -> float:
    """
    Переводит сумму из долларов США в российские рубли по заданному курсу.


        amount_usd (float): Сумма в долларах.

        float: Эквивалентная сумма в рублях.
    """
    return amount_usd * USD_TO_RUB

# Основная программа
dollars = float(input("Введите сумму в долларах ($): "))
rubles = convert_usd_to_rub(dollars)

print(f"{dollars:,.2f} $ = {rubles:,.2f} руб.".replace(",", " "))
# Введите сумму в долларах ($): 50.250
# 50.25 $ = 4 115.68 руб.