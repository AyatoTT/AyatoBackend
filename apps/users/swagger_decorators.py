"""Schema decorators using drf-spectacular."""
from drf_spectacular.utils import extend_schema, OpenApiResponse
from .serializers import (
    UserLoginSerializer,
    UserRegistrationSerializer,
    UserProfileSerializer,
)

# Для login_view — не требуем аутентификацию в схеме
login_schema = extend_schema(
    methods=['POST'],
    description="Авторизация пользователя",
    request=UserLoginSerializer,
    responses={
        200: OpenApiResponse(description='Успешный вход'),
        400: OpenApiResponse(description='Неверные учетные данные'),
    },
    auth=[],
)

# Для register_view — не требуем аутентификацию
register_schema = extend_schema(
    methods=['POST'],
    description="Регистрация нового пользователя",
    request=UserRegistrationSerializer,
    responses={
        201: OpenApiResponse(description='Пользователь успешно зарегистрирован'),
        400: OpenApiResponse(description='Неверные данные'),
    },
    auth=[],
)

# Для profile_view — используется глобальная BasicAuth
profile_schema = extend_schema(
    methods=['GET'],
    description="Получить профиль текущего пользователя",
    responses={200: UserProfileSerializer},
)

# Для update_profile_view — используется глобальная BasicAuth
update_profile_schema = extend_schema(
    methods=['PUT'],
    description="Обновить профиль пользователя",
    request=UserProfileSerializer,
    responses={200: UserProfileSerializer},
)
