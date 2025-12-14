from rest_framework.decorators import permission_classes
from rest_framework.urls import app_name
from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from rest_framework.permissions import AllowAny

from users.apps import UsersConfig
from rest_framework.routers import DefaultRouter

from users import views

app_name = UsersConfig.name

urlpatterns = [
    path('login/', TokenObtainPairView.as_view(permission_classes=(AllowAny,)), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(permission_classes=(AllowAny,)), name='token_refresh'),
    # User
    path('register/', views.UserCreateAPIView.as_view(), name='register'),
    path('list/', views.UserListAPIView.as_view(), name='user-list'),
    path('<int:pk>/', views.UserRetrieveAPIView.as_view(), name='user-get'),
    path('delete/<int:pk>/', views.UserDestroyAPIView.as_view(), name='user-delete'),
    path('update/<int:pk>/', views.UserUpdateAPIView.as_view(), name='user-update'),
]
