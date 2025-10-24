from drf_yasg import openapi
from drf_yasg.app_settings import swagger_settings
from drf_yasg.inspectors import SwaggerAutoSchema
from drf_yasg.utils import swagger_auto_schema
from rest_framework import status

class LoginAutoSchema(SwaggerAutoSchema):
    def get_security(self):
        """Возвращает схему безопасности для операций"""
        if self._is_create_operation() and 'login' in self.path:
            # Для эндпоинта логина не требуем аутентификации
            return []
        return [{'Bearer': []}]

# Создаем кастомную security схему
SWAGGER_SECURITY_SCHEMES = {
    'BasicAuth': {
        'type': 'basic',
        'description': 'Введите email и пароль для авторизации'
    },
    'Bearer': {
        'type': 'apiKey',
        'name': 'Authorization',
        'in': 'header',
        'description': 'JWT токен в формате: Bearer {token}'
    }
}