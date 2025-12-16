import os
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from dotenv import load_dotenv
from rest_framework.test import APITestCase

from habbits.models import Habit
from habbits.serializers import HabitSerializer
from habbits.tasks import send_habit_reminder

User = get_user_model()

load_dotenv(override=True)


class HabitModelTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username="test", password="12345")

    def test_habit_creation(self):
        habit = Habit.objects.create(
            user=self.user, place="Дом", time="12:00", action="Пить воду", duration=60
        )

        self.assertEqual(habit.user, self.user)
        self.assertEqual(habit.action, "Пить воду")


class HabitValidatorTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username="test", password="12345")

    def test_reward_and_related_conflict(self):
        pleasant = Habit.objects.create(
            user=self.user,
            place="Дом",
            time="10:00",
            action="Сериал",
            is_pleasant=True,
            duration=60,
        )

        data = {
            "place": "Дом",
            "time": "11:00",
            "action": "Прогулка",
            "duration": 60,
            "reward": "Чай",
            "related_habit": pleasant.id,
        }

        serializer = HabitSerializer(data=data)
        self.assertFalse(serializer.is_valid())

    def test_duration_more_than_120(self):
        data = {"place": "Дом", "time": "11:00", "action": "Прогулка", "duration": 300}

        serializer = HabitSerializer(data=data)
        self.assertFalse(serializer.is_valid())

    def test_related_habit_not_pleasant(self):
        bad = Habit.objects.create(
            user=self.user,
            place="Дом",
            time="10:00",
            action="Не приятная",
            is_pleasant=False,
            duration=60,
        )

        data = {
            "place": "Дом",
            "time": "11:00",
            "action": "Хорошая",
            "duration": 60,
            "related_habit": bad.id,
            "periodicity": 1,
        }

        serializer = HabitSerializer(data=data)
        self.assertFalse(serializer.is_valid())


class HabitAPITest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username="test", password="12345")
        self.client.force_authenticate(user=self.user)

    def test_create_habit(self):
        self.url = reverse("habbits:habit-create")
        data = {
            "place": "Дом",
            "time": "12:00",
            "action": "Пить воду",
            "duration": 60,
            "periodicity": 1,
        }

        response = self.client.post(self.url, data=data)

        self.assertEqual(response.status_code, 201)

    def test_list_habits(self):
        self.url = reverse("habbits:habit-list")
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertIn("results", response.data)


class HabitPermissionTest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user("user", "1@test.com", "12345")
        self.other = User.objects.create_user("other", "2@test.com", "12345")

        self.habit = Habit.objects.create(
            user=self.other, place="Дом", time="10:00", action="Чужая", duration=60
        )

        self.client.force_authenticate(user=self.user)

    def test_cannot_access_foreign_habit(self):
        response = self.client.get(f"habbits/habit/{self.habit.id}/")
        self.assertEqual(response.status_code, 404)


class PublicHabitTest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user("test", "t@test.com", "12345")
        self.client.force_authenticate(user=self.user)

        Habit.objects.create(
            user=self.user,
            place="Дом",
            time="10:00",
            action="Публичная",
            is_public=True,
            duration=60,
        )

    def test_public_habits_list(self):
        self.other = User.objects.create_user("other", "2@test.com", "12345")
        self.client.force_authenticate(user=self.other)
        self.url = reverse("habbits:habit-list")
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["results"]), 1)


class HabitTaskTest(TestCase):

    @patch("habbits.tasks.send_telegram_message")
    def test_send_habit_reminder(self, mock_send):
        user = User.objects.create_user("test", password="12345")
        user.telegram_id = os.getenv("TELEGRAM_ID")
        user.save()

        habit = Habit.objects.create(
            user=user, place="Дом", time="12:00", action="Тест", duration=60
        )

        send_habit_reminder(habit.id)

        mock_send.assert_called_once()
