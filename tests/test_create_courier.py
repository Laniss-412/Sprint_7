import requests
import pytest
import allure 
from urls import Urls
from helpers import register_new_courier_and_return_login_password

class TestCreateCourier:
    
    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        creds = register_new_courier_and_return_login_password()
        payload = {"login": "new_" + creds[0],
                   "password": creds[1],
                   "firstName": creds[2]}
        with allure.step("Отправка запроса на создание курьера"):
            response = requests.post(Urls.CREATE_COURIER_URL, data=payload)

        with allure.step("Проверка статус-кода и тела ответа"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}

    @allure.title("Ошибка при создании дубликата курьера")
    def test_create_duplicate_couier_error(self):
        creds = register_new_courier_and_return_login_password()
        payload = {"login": creds[0],
                   "password": creds[1],
                   "firstName": creds[2]}
        
        with allure.step("Отправка повторного запроса с теми же данными"):
            response = requests.post(Urls.CREATE_COURIER_URL, data=payload)

        with allure.step("Проверка ошибки 409 и сообщения"):
            assert response.status_code == 409
            assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.title("Успешный логин курьера")
    def test_login_succes(self):
        creds = register_new_courier_and_return_login_password()
        payload = {"login": creds[0],
                   "password": creds[1]}
        
        with allure.step("Отправка запроса на логин курьера"):
            response = requests.post(Urls.LOGIN_COURIER_URL, data=payload)

        with allure.step("Проверка успешного входа и наличия ID"):
            assert response.status_code == 200
            assert "id" in response.json()
    
    @allure.title("Ошибка логина с неправильным паролем")
    def test_login_with_wrong_password_error(self):
        creds = register_new_courier_and_return_login_password()
        payload = {"login": creds[0],
                   "password": "wrong_password_143"}
        
        with allure.step("Отправка запроса с неверным паролем"):
            response = requests.post(Urls.LOGIN_COURIER_URL, data=payload)

        with allure.step("Проверка ошибки 404 и сообщения 'Учетная запись не найдена'"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка при создании курьера: пропущено обязательное поле {missing_field}")
    @pytest.mark.parametrize("payload, missing_field", [({"password": "123", "firstName": "Arkadiy"}, "login"),
                                                        ({"login": "arkadiy_login", "firstName": "Arkadiy"}, "password")])
    def test_create_courier_with_login_error(self, payload, missing_field):
        with allure.step(f"Отправка запроса на создание курьера без поля {missing_field}"):
            response = requests.post(Urls.CREATE_COURIER_URL, data=payload)

        with allure.step("Проверка ошибки 400 и сообщения о нехватке данных"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"