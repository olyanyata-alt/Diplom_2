import allure
import requests

from data import Url, ResponseMessages


class TestLoginUser:

    @allure.title('Вход под существующим пользователем')
    def test_login_existing_user_success(self, registered_user):
        login_data = {
            'email': registered_user['user']['email'],
            'password': registered_user['user']['password']
        }

        with allure.step('Отправить запрос на авторизацию существующего пользователя'):
            response = requests.post(
                f'{Url.MAIN_URL}{Url.LOGIN_USER}',
                json=login_data
            )

        assert response.status_code == 200
        assert response.json()['success'] is True

    @allure.title('Вход с неверным логином')
    def test_login_with_incorrect_email_error(self, registered_user):
        login_data = {
            'email': 'incorrect_email@yandex.ru',
            'password': registered_user['user']['password']
        }

        with allure.step('Отправить запрос на авторизацию с неверным логином'):
            response = requests.post(
                f'{Url.MAIN_URL}{Url.LOGIN_USER}',
                json=login_data
            )

        assert response.status_code == 401
        assert response.json()['message'] == ResponseMessages.INCORRECT_LOGIN_DATA

    @allure.title('Вход с неверным паролем')
    def test_login_with_incorrect_password_error(self, registered_user):
        login_data = {
            'email': registered_user['user']['email'],
            'password': 'incorrect_password'
        }

        with allure.step('Отправить запрос на авторизацию с неверным паролем'):
            response = requests.post(
                f'{Url.MAIN_URL}{Url.LOGIN_USER}',
                json=login_data
            )

        assert response.status_code == 401
        assert response.json()['message'] == ResponseMessages.INCORRECT_LOGIN_DATA