from django.urls import path
from rest_framework.routers import DefaultRouter
from rest_framework.urls import app_name

from habbits import views
from habbits.apps import HabbitsConfig

# from habbits.views import HabitViewSet
app_name = HabbitsConfig.name

router = DefaultRouter()
urlpatterns = [
    path("habit/create/", views.HabitCreateAPIView.as_view(), name="habit-create"),
    path("habit/", views.HabitListAPIView.as_view(), name="habit-list"),
    path("habit-public/", views.HabitPublicListAPIView.as_view(), name="habit-public-list"),
    path("habit/<int:pk>/", views.HabitRetrieveAPIView.as_view(), name="habit-get"),
    path(
        "habit/delete/<int:pk>/",
        views.HabitDestroyAPIView.as_view(),
        name="habit-delete",
    ),
    path(
        "habit/update/<int:pk>/",
        views.HabitUpdateAPIView.as_view(),
        name="habit-update",
    ),
] + router.urls
