from rest_framework.serializers import ValidationError


class HabitValidator:

    def __call__(self, attrs):
        reward = attrs.get("reward")
        related = attrs.get("related_habit")
        is_pleasant = attrs.get("is_pleasant")
        duration = attrs.get("duration")
        periodicity = attrs.get("periodicity")

        if reward and related:
            raise ValidationError(
                "Нельзя указывать одновременно вознаграждение и связанную привычку"
            )

        if duration > 120:
            raise ValidationError("Время выполнения не должно превышать 120 секунд")

        if periodicity > 7:
            raise ValidationError("Нельзя выполнять привычку реже 1 раза в 7 дней")

        if related and not related.is_pleasant:
            raise ValidationError("Связанная привычка должна быть приятной")

        if is_pleasant and (reward or related):
            raise ValidationError(
                "У приятной привычки не может быть вознаграждения или связанной привычки"
            )
