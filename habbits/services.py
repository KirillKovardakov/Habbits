import json

import requests
from django.conf import settings
from django_celery_beat.models import IntervalSchedule, PeriodicTask


def send_telegram_message(chat_id: int, text: str):
    """
    Отправляет сообщение пользователю в Telegram
    """
    url = f"{settings.TELEGRAM_URL}" f"{settings.TELEGRAM_BOT_TOKEN}/sendMessage"

    payload = {"chat_id": chat_id, "text": text}

    response = requests.post(url, json=payload)
    response.raise_for_status()


def create_habit_task(habit):
    """
    Создаёт периодическую задачу для привычки
    """
    schedule, _ = IntervalSchedule.objects.get_or_create(
        every=habit.periodicity,
        period=IntervalSchedule.DAYS,
    )

    PeriodicTask.objects.create(
        interval=schedule,
        name=f"habit-{habit.id}",
        task="habits.tasks.send_habit_reminder",
        args=json.dumps([habit.id]),
    )
