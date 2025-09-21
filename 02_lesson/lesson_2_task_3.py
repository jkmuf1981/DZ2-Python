import math

# Функция расчета площади квадрата
def square(side):
    area = side * side  # Вычисляем площадь

    # Если сторона не целое число, округляем площадь вверх
    if not isinstance(side, int):
        area = math.ceil(area)

    return area

# Проверим работу функции с жестким значением 5.5
side_length = 5.5  # Здесь установлено точное значение для тестирования
area_result = square(side_length)

# Выводим результат
print(f"Площадь квадрата со стороной {side_length} равна {area_result}.")