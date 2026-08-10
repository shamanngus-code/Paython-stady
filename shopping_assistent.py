# 1. создаем функцию получения цены с защитой от отрицательной цены.

def get_valid_price(promt):
    while True:
        price = float(input(promt))
        if price >= 0:
            return price
        else:
            print("Ошибка: цена не может быть отрицательной. Попробуйте снова.")

# 2. Функция получения максимального числа в списке.
def find_max_price(prices_list):
    max_price = prices_list[0]
    for price in prices_list:
        if price > max_price:
            max_price = price
    return max_price

# 3. Функция подсчета цены и среднего чека.
def calculate_stats(prices_list):
    total_sum = 0
    for price in prices_list:
        total_sum += (price)

# Защита от деления на 0
    if len(prices_list) > 0:
        average = total_sum / len(prices_list)
    else:
        average = 0

    return total_sum, average

# Функция применения скидки.
def apply_discount(total_sum, threshold, discount_percent):
    if total_sum > threshold:
        discount_amount = total_sum * discount_percent / 100
        final_sum = total_sum - discount_amount
    else:
        return total_sum, 0 # Скидки нет

# Основной блок

def main():
    print("=== Консольный помощник по покупкам ===")
    
    name = input("Как вас зовут?")
    num_purchases = int(input("Сколько товаров вы купили?"))

    prices = [] # пустой список для хранения цен

    # Тут собираем цены в цикле
    for i in range(num_purchases):
        price = get_valid_price(f"Введите стоимость покупки №{i + 1}: ")
        prices.append(price) # добавляем цену в список

    treshold = float(input("Введите порог суммы для получения скидки: "))
    discount_percent = 10 #float(input("Введите процент скидки: "))  # Тут могли бы спрашивать у пользователя.

    #  обработка данных
    max_price = find_max_price(prices)
    total_sum, average = calculate_stats(prices)
    final_sum, discount_amount = apply_discount(total_sum, treshold, discount_percent)

    # Вывод результатов
    print("\n=== Результаты ===")
    print(f"Итоговый чек для: {name}")
    print(f"Количество покупок: {num_purchases}")
    print(f"Общая сумма: {total_sum:.2f} руб")
    print(f"Средний чек: {average:.2f} руб")
    print(f"Самая дорогая покупка: {max_price:.2f} руб")

    if discount_amount > 0:
        print(f"Поздравляем! Вы получили скидку: {discount_amount:.2f} руб")

    print(f"К ОПЛАТЕ: {final_sum:.2f} руб")
    print("=====================")

if __name__ == "__main__":
    main()