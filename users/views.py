from rest_framework import generics
from rest_framework.permissions import AllowAny

from users.serializers import UserSerializer

from .models import CustomUser


class UserCreateAPIView(generics.CreateAPIView):
    serializer_class = UserSerializer
    queryset = CustomUser.objects.all()
    permission_classes = (AllowAny,)

    def perform_create(self, serializer):
        # Создаем пользователя, но не сохраняем его в базу данных
        user = serializer.validated_data
        password = user.pop("password")  # Извлекаем пароль
        # user_instance.username = user_instance.email
        user_instance = CustomUser(**user)  # Создаем экземпляр пользователя
        user_instance.set_password(password)  # Устанавливаем зашифрованный пароль
        user_instance.is_active = True  # Устанавливаем нужные поля
        user_instance.save()  # Сохраняем пользователя в базе


class UserListAPIView(generics.ListAPIView):
    serializer_class = UserSerializer
    queryset = CustomUser.objects.all()


class UserRetrieveAPIView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    queryset = CustomUser.objects.all()


class UserUpdateAPIView(generics.UpdateAPIView):
    serializer_class = UserSerializer
    queryset = CustomUser.objects.all()


class UserDestroyAPIView(generics.DestroyAPIView):
    serializer_class = UserSerializer
    queryset = CustomUser.objects.all()
