import requests
import allure
from urls import Urls
from helpers import generate_courier_data
from data import CourierError

class TestLoginCourier:
    @allure.title("Успешный логин курьера")
    def test_login_succes(self):
        with allure.step("Регистрация и подготовка данных"):
            payload = generate_courier_data()
            requests.post(Urls.CREATE_COURIER_URL, data=payload)
        
        with allure.step("Отправка запроса на логин"):
            login_data = {"login": payload["login"], "password": payload["password"]}
            response = requests.post(Urls.LOGIN_COURIER_URL, data=login_data)

        with allure.step("Проверка наличия id в ответе"):
            assert response.status_code == 200
            assert "id" in response.json()

    @allure.title("Ошибка логина: Переданы не все обязательные поля")
    def test_login_with_field_error(self):
        with allure.step("Подготовка данных без пароля"):
            payload = {"login": "random_login"}

        with allure.step("Отправка запроса без пароля"):
            response = requests.post(Urls.LOGIN_COURIER_URL, data=payload)

        with allure.step("Проверка получения статус-кода 504"):
            assert response.status_code == 504

    @allure.title("Ошибка логина: несуществующий пользователь")
    def test_login_wrong_credentials_error(self):
        with allure.step("Подготовка данных несуществующего пользователя"):
            payload = {"login": "no_user_1212",
                   "password": "no_pasword_1212"}
        
        with allure.step("Отправка запроса с несуществующими данными"):
            response = requests.post(Urls.LOGIN_COURIER_URL, data=payload)

        with allure.step("Проверка ошибки 404 с сообщением 'Учетная запись не найдена'"):
            assert response.status_code == 404
            assert response.json()["message"] == CourierError.ACCOUNT_NOT_FOUND

    