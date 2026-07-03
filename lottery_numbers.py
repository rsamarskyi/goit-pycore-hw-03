import random


def get_numbers_ticket(min_val, max_val, quantity):
    """
    Генерує набір унікальних випадкових чисел для лотерейного білета.

    :param min_val: мінімальне можливе число, не менше 1
    :param max_val: максимальне можливе число, не більше 1000
    :param quantity: кількість чисел, які потрібно вибрати
    :return: відсортований список унікальних випадкових чисел
    """
    if not all(isinstance(x, int) for x in (min_val, max_val, quantity)):
        return []

    if min_val < 1 or max_val > 1000:
        return []

    if min_val >= max_val:
        return []

    if quantity < 1:
        return []

    if quantity > max_val - min_val + 1:
        return []

    numbers = random.sample(range(min_val, max_val + 1), quantity)

    return sorted(numbers)

print(get_numbers_ticket(1, 36, 5))
print(get_numbers_ticket(1, 49, 6))
print(get_numbers_ticket(10, 20, 4))
print(get_numbers_ticket(0, 49, 6))      # []
print(get_numbers_ticket(1, 1001, 6))   # []
print(get_numbers_ticket(1, 5, 10))     # []