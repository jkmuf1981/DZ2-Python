lst = ['🍇', '🍑', '🍐', '🍊', '🍌', '🍎']


def print_first_and_last(fruits_list):
    if len(fruits_list) > 0:
        print("Первый элемент:", fruits_list[0])
        print("Последний элемент:", fruits_list[-1])
    else:
        print("Список пуст.")


print_first_and_last(lst)