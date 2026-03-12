import random

def get_numbers_ticket(min: int, max: int, quantity: int) -> list:
    """
    Генерує список унікальних випадкових чисел у заданому діапазоні.
    
    :param min: мінімальне число (>= 1)
    :param max: максимальне число (<= 1000)
    :param quantity: кількість чисел для вибору
    :return: відсортований список унікальних чисел або пустий список при некоректних параметрах
    """
    
    # Перевірка коректності параметрів
    if (
        min < 1 or
        max > 1000 or
        min > max or
        quantity < 1 or
        quantity > (max - min + 1)
    ):
        return []
    
    # Генеруємо унікальні числа
    numbers = random.sample(range(min, max + 1), quantity)
    
    # Повертаємо відсортований список
    return sorted(numbers)