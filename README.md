# Habbits

Backend-сервис для управления привычками с уведомлениями через Telegram.

---

## 🧠 Описание

Habbits — это сервис, в котором пользователь может:

- создавать полезные и приятные привычки;
- указывать место, время, периодичность и награду;
- назначать связанные привычки;
- получать напоминания в Telegram;
- видеть свои привычки через REST API;
- просматривать публичные привычки других пользователей.

Проект реализован с использованием Django + Django REST Framework, Celery, Redis и Telegram Bot API.

---

## 📦 Основные функции

✔️ Регистрация и аутентификация (JWT)  
✔️ CRUD привычек  
✔️ Публичные привычки  
✔️ Планирование напоминаний  
✔️ Интеграция с Telegram для уведомлений  
✔️ Валидаторы для бизнес-логики  
✔️ Pагинация по 5 элементов на страницу  
✔️ Автоматическая документация API

---

## 🧱 Архитектура

backend/
├── config/
│ ├── settings.py
│ ├── urls.py
├── users/ # Модели и API пользователей
├── habits/ # Основное приложение привычек
├── telegram_app/ # Telegram Bot & сервисы
├── manage.py
├── celery.py
├── .env.example
├── requirements.txt / pyproject.toml


---

## 🚀 Запуск проекта

1. Клонировать репозиторий:
    ```bash
    git clone https://github.com/KirillKovardakov/Habbits.git
    cd Habbits
    ```

2. Настроить `.env` (пример в `.env.example`):
    ```bash
    DJANGO_SECRET_KEY=your_secret
    TELEGRAM_BOT_TOKEN=123456:ABC-def...
    REDIS_URL=redis://127.0.0.1:6379
    ```

3. Установить зависимости:
    ```bash
    pip install -r requirements.txt
    ```

4. Применить миграции:
    ```bash
    python manage.py migrate
    ```

5. Запустить сервер:
    ```bash
    python manage.py runserver
    ```

---

## 🐝 Celery (напоминания)

Запустить Redis:

```bash
redis-server
```

Запустить worker:

```bash
celery -A config worker -l info -P solo
```

Запустить beat-планировщик:

```bash
celery -A config beat -l info
```

🧪 Тестирование

Тесты написаны с использованием unittest и покрывают:

модели и валидаторы;

API CRUD привычек;

права доступа;

публичные привычки;

Celeryʼзадачи (mock Telegram).

Запуск тестов:

```bash
python manage.py test
```

📜 API
🔐 Авторизация

POST /users/register/ — регистрация

POST /users/login/ — получение JWT токена

🗂 Привычки

GET /habits/ — список своих привычек (пагинация)

GET /habits/public/ — публичные привычки

POST /habits/ — создать привычку

PUT /habits/{id}/ — обновить

DELETE /habits/{id}/ — удалить

⏱ Привычки

Модель привычки включает:

| Поле          | Описание                    |
| ------------- | --------------------------- |
| user          | Владелец привычки           |
| place         | Место выполнения            |
| time          | Время                       |
| action        | Действие                    |
| is_pleasant   | Приятная ли привычка        |
| related_habit | Связанная привычка          |
| reward        | Вознаграждение              |
| periodicity   | Периодичность (дни)         |
| duration      | Время выполнения (<=120s)   |
| is_public     | Доступна в публичном списке |

🤖 Telegram-уведомления

Чтобы получать уведомления:

Открой Telegram-бота (BotFather → твой бот).

Нажми /start.

Скопируй свой chat_id.

Сохрани его в профиле (в API).

При наступлении времени привычки бот пришлёт напоминание.

📌 Бот может писать только после того, как пользователь начал диалог.

📄 Документация

Автоматическая документация доступна в браузере:

/swagger/

/redoc/

🧠 Бизнес-логика

Привычка не может иметь одновременно reward и related_habit.

duration ≤ 120 секунд.

related_habit может быть только приятной.

Приятная привычка не имеет reward и related_habit.

periodicity ≥ 1 день, не более 7.
