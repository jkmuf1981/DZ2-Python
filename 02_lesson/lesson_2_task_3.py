import math

# Функция вычисления площади квадрата
def square(side):
    """Возвращает площадь квадрата."""
    area = side * side  # Площадь квадрата - сторона умноженная сама на себя

    # Округляем вверх, если переданная сторона не целая
    if not isinstance(side, int):
        area = math.ceil(area)

    return area

# Основной блок для демонстрации работы функции
if __name__ == "__main__":
    side_length = float(input("Введите длину стороны квадрата: "))
    area_result = square(side_length)
    print(f"Площадь квадрата со стороной {side_length} равна {area_result}.")