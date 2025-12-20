from rest_framework.serializers import ModelSerializer

from .models import CustomUser


class UserSerializer(ModelSerializer):

    class Meta:
        model = CustomUser
        fields = [
            "id",
            "email",
            "phone_number",
            "country",
            "is_active",
            "user_permissions",
            "password",
        ]
        # fields='__all__'
