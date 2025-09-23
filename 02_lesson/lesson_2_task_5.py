


# Функция, определяющая сезон по номеру месяца
def month_to_season(month):
    if month in [12, 1, 2]:  # Зимние месяцы
        return "Зима"
    elif month in [3, 4, 5]:  # Весенние месяцы
        return "Весна"
    elif month in [6, 7, 8]:  # Летние месяцы
        return "Лето"
    elif month in [9, 10, 11]:  # Осенние месяцы
        return "Осень"
    else:
        return "Некорректный номер месяца"

# Демонстрационный вызов функции
if __name__ == "__main__":
    season = month_to_season(2)  # Передаем второй месяц (февраль)
    print(season)  # Выведет "Зима"

season = month_to_season(6)
print(season)  # Вернёт "Лето"