from django.contrib import admin
from django.urls import path, include

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('swagger/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='docs'),

    path('admin/', admin.site.urls),
    path('habbits/', include('habbits.urls', namespace='habbits')),
    path('users/', include('users.urls', namespace='users')),
]
