def is_year_leap(year):
    """
    Определяет, является ли год високосным.

    Параметры:
    year (int): Год, который нужно проверить.

    Возвращаемое значение:
    bool: True, если год високосный, False — если нет.
    """
    if year % 4 != 0 or (year % 100 == 0 and year % 400 != 0):
        return False
    else:
        return True


# Основная часть программы
if __name__ == "__main__":
    test_year = 2024  # тестируемый год
    result = is_year_leap(test_year)  # получаем результат проверки
    print(f'год {test_year}: {result}')