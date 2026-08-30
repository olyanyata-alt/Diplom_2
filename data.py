class Url:
    MAIN_URL = 'https://stellarburgers.education-services.ru/'
    CREATE_USER = 'api/auth/register'
    LOGIN_USER = 'api/auth/login'
    USER = 'api/auth/user'
    ORDER = 'api/orders'
    INGREDIENTS = 'api/ingredients'


class ResponseMessages:
    # Ожидаемые сообщения в ответах API
    USER_ALREADY_EXISTS = 'User already exists'
    REQUIRED_FIELDS = 'Email, password and name are required fields'
    INCORRECT_LOGIN_DATA = 'email or password are incorrect'
    INGREDIENT_IDS_REQUIRED = 'Ingredient ids must be provided'
