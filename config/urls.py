# config/urls.py
from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

schema_url_name = 'schema'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/users/', include('apps.users.urls')),

    # OpenAPI schema & docs via drf-spectacular
    path('api/schema/', SpectacularAPIView.as_view(), name=schema_url_name),
    path('', SpectacularSwaggerView.as_view(url_name=schema_url_name), name='swagger-ui'),
    path('swagger/', SpectacularSwaggerView.as_view(url_name=schema_url_name), name='swagger-ui-alt'),
    path('docs/', SpectacularRedocView.as_view(url_name=schema_url_name), name='schema-redoc'),

]
