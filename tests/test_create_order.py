import allure
import requests

from data import Url, ResponseMessages


class TestCreateOrder:

    @allure.title('Создание заказа с авторизацией')
    def test_create_order_with_authorization_success(
            self, registered_user, ingredient_ids):

        order_data = {
            'ingredients': ingredient_ids
        }

        headers = {
            'Authorization': registered_user['access_token']
        }

        with allure.step('Отправить запрос на создание заказа с авторизацией'):
            response = requests.post(
                f'{Url.MAIN_URL}{Url.ORDER}',
                json=order_data,
                headers=headers
            )

        assert response.status_code == 200
        assert response.json()['success'] is True

    @allure.title('Создание заказа без авторизации')
    def test_create_order_without_authorization_success(self, ingredient_ids):

        order_data = {
            'ingredients': ingredient_ids
        }

        with allure.step('Отправить запрос на создание заказа без авторизации'):
            response = requests.post(
                f'{Url.MAIN_URL}{Url.ORDER}',
                json=order_data
            )

        assert response.status_code == 200
        assert response.json()['success'] is True

    @allure.title('Создание заказа с ингредиентами')
    def test_create_order_with_ingredients_success(
            self, registered_user, ingredient_ids):

        order_data = {
            'ingredients': ingredient_ids
        }

        headers = {
            'Authorization': registered_user['access_token']
        }

        with allure.step('Отправить запрос на создание заказа с ингредиентами'):
            response = requests.post(
                f'{Url.MAIN_URL}{Url.ORDER}',
                json=order_data,
                headers=headers
            )

        assert response.status_code == 200
        assert response.json()['success'] is True

    @allure.title('Создание заказа без ингредиентов')
    def test_create_order_without_ingredients_error(self, registered_user):

        order_data = {
            'ingredients': []
        }

        headers = {
            'Authorization': registered_user['access_token']
        }

        with allure.step('Отправить запрос на создание заказа без ингредиентов'):
            response = requests.post(
                f'{Url.MAIN_URL}{Url.ORDER}',
                json=order_data,
                headers=headers
            )

        assert response.status_code == 400
        assert response.json()['message'] == ResponseMessages.INGREDIENT_IDS_REQUIRED

    @allure.title('Создание заказа с неверным хешем ингредиента')
    def test_create_order_with_invalid_ingredient_hash_error(self, registered_user):

        order_data = {
            'ingredients': ['incorrect_ingredient_hash']
        }

        headers = {
            'Authorization': registered_user['access_token']
        }

        with allure.step('Отправить запрос на создание заказа с неверным хешем ингредиента'):
            response = requests.post(
                f'{Url.MAIN_URL}{Url.ORDER}',
                json=order_data,
                headers=headers
            )

        assert response.status_code == 500