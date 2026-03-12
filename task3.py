import re

def normalize_phone(phone_number: str) -> str:
    """
    Нормалізує номер телефону до стандартного формату.
    Видаляє всі символи, крім цифр та '+'.
    Якщо міжнародний код відсутній, додає '+38'.
    """

    # Видаляємо зайві пробіли по краях
    phone_number = phone_number.strip()

    # Видаляємо всі символи, крім цифр і '+'
    phone_number = re.sub(r"[^\d+]", "", phone_number)

    # Якщо номер починається з '+'
    if phone_number.startswith("+"):
        return phone_number

    # Якщо номер починається з '380'
    if phone_number.startswith("380"):
        return "+" + phone_number

    # В інших випадках додаємо '+38'
    return "+38" + phone_number