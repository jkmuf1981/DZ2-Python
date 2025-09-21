def is_year_leap(year):
    if year % 4 != 0 or (year % 100 == 0 and year % 400 != 0):
        return False
    else:
        return True


test_year = 2024
result = is_year_leap(test_year)



print(f'год {test_year}: {result}')