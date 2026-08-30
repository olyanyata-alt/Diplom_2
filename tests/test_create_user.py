import allure
import pytest
import requests

from data import Url, ResponseMessages


class TestCreateUser:

    @allure.title('Создание уникального пользователя')
    def test_create_unique_user_success(self, user_data):
        with allure.step('Отправить запрос на создание уникального пользователя'):
            response = requests.post(
                f'{Url.MAIN_URL}{Url.CREATE_USER}',
                json=user_data
            )

        assert response.status_code == 200
        assert response.json()['success'] is True

    @allure.title('Создание пользователя, который уже зарегистрирован')
    def test_create_existing_user_error(self, user_data):
        with allure.step('Создать уникального пользователя'):
            requests.post(
                f'{Url.MAIN_URL}{Url.CREATE_USER}',
                json=user_data
            )

        with allure.step('Повторно отправить запрос на создание пользователя с теми же данными'):
            response = requests.post(
                f'{Url.MAIN_URL}{Url.CREATE_USER}',
                json=user_data
            )

        assert response.status_code == 403
        assert response.json()['message'] == ResponseMessages.USER_ALREADY_EXISTS

    @allure.title('Создание пользователя без обязательного поля')
    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_create_user_without_required_field_error(self, user_data, missing_field):
        with allure.step(f'Удалить обязательное поле "{missing_field}" из данных пользователя'):
            user_data.pop(missing_field)

        with allure.step('Отправить запрос на создание пользователя'):
            response = requests.post(
                f'{Url.MAIN_URL}{Url.CREATE_USER}',
                json=user_data
            )

        assert response.status_code == 403
        assert response.json()['message'] == ResponseMessages.REQUIRED_FIELDS