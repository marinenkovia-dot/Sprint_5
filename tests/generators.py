import random
import string

def generate_email(first_name: str, last_name: str, cohort: str) -> str:

    digits = ''.join(random.choices(string.digits, k=3))
    return f"{first_name}_{last_name}_{cohort}_{digits}@yandex.ru"

def generate_password(length: int = 8) -> str:
    if length < 6:
        length = 6
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length))
