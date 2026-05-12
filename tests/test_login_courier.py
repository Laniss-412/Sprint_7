import requests
import pytest
import allure
from urls import Urls
from helpers import register_new_courier_and_return_login_password

class TestLoginCourier:
    @allure.title("Успешный логин курьера")
    def test_login_succes(self):
        creds = register_new_courier_and_return_login_password()
        payload = {"login": creds[0],
                   "password": creds[1]}
        
        with allure.step("Отправка запроса на логин"):
            response = requests.post(Urls.LOGIN_COURIER_URL, data=payload)

        with allure.step("Проверка наличия id в ответе"):
            assert response.status_code == 200
            assert "id" in response.json()

    @allure.title("Ошибка логина: Переданы не все обязательные поля")
    def test_login_with_field_error(self):
        payload = {"login": "random_login"}

        with allure.step("Отправка запроса без пароля"):
            response = requests.post(Urls.LOGIN_COURIER_URL, data=payload)

        with allure.step("Проверка получения статус-кода 504"):
            assert response.status_code == 504

    @allure.title("Ошибка логина: несуществующий пользователь")
    def test_login_wrong_credentials_error(self):
        payload = {"login": "no_user_1212",
                   "password": "no_pasword_1212"}
        
        with allure.step("Отправка запроса с несуществующими данными"):
            response = requests.post(Urls.LOGIN_COURIER_URL, data=payload)

        with allure.step("Проверка ошибки 404 с сообщением 'Учетная запись не найдена'"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"

    