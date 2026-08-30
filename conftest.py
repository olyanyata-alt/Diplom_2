import pytest
import requests

from data import Url
from generators import generate_user_data


@pytest.fixture
def user_data():
    # генерируем данные нового пользователя
    user = generate_user_data()

    # передаём копию данных пользователя в тест
    yield user.copy()

    # формируем данные для авторизации пользователя
    login_data = {
        'email': user['email'],
        'password': user['password']
    }

    # авторизуем пользователя после выполнения теста
    response = requests.post(
        f'{Url.MAIN_URL}{Url.LOGIN_USER}',
        json=login_data
    )

    # если пользователь был создан, получаем его токен и удаляем
    if response.status_code == 200:
        access_token = response.json()['accessToken']

        requests.delete(
            f'{Url.MAIN_URL}{Url.USER}',
            headers={'Authorization': access_token}
        )


@pytest.fixture
def registered_user():
    # генерируем данные нового пользователя
    user = generate_user_data()

    # регистрируем пользователя
    response = requests.post(
        f'{Url.MAIN_URL}{Url.CREATE_USER}',
        json=user
    )

    # сохраняем токен созданного пользователя
    access_token = response.json()['accessToken']

    # передаём в тест данные пользователя и токен
    yield {
        'user': user,
        'access_token': access_token
    }

    # удаляем созданного пользователя после выполнения теста
    requests.delete(
        f'{Url.MAIN_URL}{Url.USER}',
        headers={'Authorization': access_token}
    )


@pytest.fixture
def ingredient_ids():
    # получаем список доступных ингредиентов
    response = requests.get(
        f'{Url.MAIN_URL}{Url.INGREDIENTS}'
    )

    # получаем хеши первых двух ингредиентов из списка
    ingredients = [
        response.json()['data'][0]['_id'],
        response.json()['data'][1]['_id']
    ]

    # передаём хеши ингредиентов в тест
    return ingredients