from celery import shared_task

from habbits.services import send_telegram_message

from .models import Habit


@shared_task
def send_habit_reminder(habit_id: int):
    """
    Отправляет напоминание о привычке
    """
    habit = Habit.objects.get(id=habit_id)

    if not habit.user.telegram_id:
        return

    message = (
        f"⏰ Напоминание!\n\n"
        f"Привычка: {habit.action}\n"
        f"Место: {habit.place}\n"
        f"Время: {habit.time}"
    )

    send_telegram_message(chat_id=habit.user.telegram_id, text=message)
