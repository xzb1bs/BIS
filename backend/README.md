# Django Backend для BIS Auth

Django REST Framework бэкенд для авторизации с поддержкой PostgreSQL.

## Установка

1. Создайте виртуальное окружение:
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Создайте файл `.env` в корне проекта (на уровне `backend/`) со следующими настройками:
```env
# Database settings
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432

# Django settings
SECRET_KEY=your-secret-key-here-change-in-production
DEBUG=True
```

4. Выполните миграции:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. (Опционально) Создайте суперпользователя для доступа к админ-панели:
```bash
python manage.py createsuperuser
```

6. Запустите сервер разработки:
```bash
python manage.py runserver
```

Сервер будет доступен по адресу `http://localhost:8000`

## API Endpoints

### Health Check
- **GET** `/health`
- Возвращает: `{"status": "ok"}`

### Регистрация
- **POST** `/register`
- Тело запроса:
```json
{
  "name": "Имя пользователя",
  "email": "user@example.com",
  "password": "password123",
  "password_confirm": "password123"
}
```
- Успешный ответ: `{"message": "Пользователь успешно зарегистрирован"}`
- Ошибка: `{"detail": "описание ошибки"}`

### Вход
- **POST** `/login`
- Тело запроса:
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```
- Успешный ответ: `{"message": "Вход выполнен успешно"}`
- Ошибка: `{"detail": "описание ошибки"}`

## Структура проекта

```
backend/
├── config/          # Настройки Django проекта
│   ├── settings.py  # Основные настройки, БД, CORS
│   └── urls.py      # Главный URL конфиг
├── authentication/  # Приложение авторизации
│   ├── models.py    # Модель User
│   ├── views.py     # API views
│   ├── serializers.py # Сериализаторы для валидации
│   └── urls.py      # URL маршруты для API
├── manage.py
└── requirements.txt
```

## База данных

Проект использует PostgreSQL. Убедитесь, что:
- PostgreSQL установлен и запущен
- База данных создана
- Данные для подключения указаны в `.env`

## CORS

CORS настроен для работы с фронтендом на `http://localhost:5173`. Для продакшена обновите `CORS_ALLOWED_ORIGINS` в `settings.py`.

