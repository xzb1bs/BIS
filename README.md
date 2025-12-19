# BIS Project (FastAPI + Vue)

Haircut that you wish
Приложения для получения рекоменлации для стрижек.

## Стек
- Backend: FastAPI, SQLAlchemy, PostgreSQL, Passlib (bcrypt)
- Frontend: Vue 3 (Vite), Vue Router, Axios

## Структура
```
backend/
  app/
    main.py
    models.py
    database.py
    schemas.py
  requirements.txt
frontend/
  package.json
  vite.config.js
  index.html
  src/
    main.js
    App.vue
    router/index.js
    services/api.js
    views/Login.vue
    views/Register.vue
```

## Подготовка базы данных
Создайте базу данных PostgreSQL и пользователя (пример для локальной машины):
```
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```
Сформируйте строку подключения:
```
postgresql+psycopg2://DB_USER:DB_PASSWORD@DB_HOST:DB_PORT/DB_NAME
```

## Настройка Backend
1) Перейдите в папку `backend` и создайте виртуальное окружение (рекомендуется):
```
py -m venv venv
./venv/Scripts/Activate.ps1
```
2) Установите зависимости:
```
pip install -r requirements.txt
```
3) Создайте файл `.env` в `backend/` со значениями:
```
DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/postgres
FRONTEND_ORIGIN=http://localhost:5173
```
4) Запустите сервер разработки:
```
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
Проверка: `GET http://localhost:8000/health` -> `{ "status": "ok" }`.

## Настройка Frontend
1) Перейдите в `frontend` и установите зависимости:
```
npm install
```
2) (Опционально) создайте `.env` в `frontend`:
```
VITE_API_BASE=http://localhost:8000
```
3) Запустите dev сервер:
```
npm run dev
```
Откройте `http://localhost:5173`.

## Использование
- Страница Регистрация отправляет `POST /register` с `{ name, email, password }`.
- Страница Вход отправляет `POST /login` с `{ email, password }`.
- Ответы возвращаются в JSON: `{ status: "success"|"error", message: string }`.

Примечание: пароли сохраняются в хэшированном виде (bcrypt).








