from django.urls import path
from rest_framework.permissions import AllowAny
from rest_framework.urls import app_name
from rest_framework_simplejwt.views import (TokenObtainPairView,
                                            TokenRefreshView)

from users import views
from users.apps import UsersConfig

app_name = UsersConfig.name

urlpatterns = [
    path(
        "login/",
        TokenObtainPairView.as_view(permission_classes=(AllowAny,)),
        name="login",
    ),
    path(
        "token/refresh/",
        TokenRefreshView.as_view(permission_classes=(AllowAny,)),
        name="token_refresh",
    ),
    # User
    path("register/", views.UserCreateAPIView.as_view(), name="register"),
    path("list/", views.UserListAPIView.as_view(), name="user-list"),
    path("<int:pk>/", views.UserRetrieveAPIView.as_view(), name="user-get"),
    path("delete/<int:pk>/", views.UserDestroyAPIView.as_view(), name="user-delete"),
    path("update/<int:pk>/", views.UserUpdateAPIView.as_view(), name="user-update"),
]
