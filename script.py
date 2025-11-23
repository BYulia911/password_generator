import random
import string

password_lenght = int(input('Введите длину пароля: '))
symbols = string.ascii_letters + string.digits + string.punctuation

password = ''.join(random.choice(symbols) for _ in range(password_lenght))
print(f'Ваш пароль: {password}')