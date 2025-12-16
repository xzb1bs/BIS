"""
Скрипт для создания суперпользователя Django
"""
import os
import django

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

# Данные для суперпользователя
EMAIL = 'admin@example.com'
PASSWORD = 'admin123'
NAME = 'Admin'

# Проверяем, существует ли уже суперпользователь с таким email
if User.objects.filter(email=EMAIL).exists():
    print(f'Суперпользователь с email "{EMAIL}" уже существует.')
    print('Если хотите сбросить пароль, используйте:')
    print(f'python manage.py changepassword {EMAIL}')
else:
    # Создаем суперпользователя
    user = User.objects.create_superuser(
        email=EMAIL,
        username=EMAIL,
        password=PASSWORD,
        name=NAME
    )
    print('=' * 50)
    print('Суперпользователь успешно создан!')
    print('=' * 50)
    print(f'Email: {EMAIL}')
    print(f'Пароль: {PASSWORD}')
    print('=' * 50)
    print('\nАдмин-панель доступна по адресу: http://localhost:8000/admin/')
    print('\n⚠️  ВАЖНО: Измените пароль после первого входа!')

