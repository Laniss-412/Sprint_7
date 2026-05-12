import requests
import pytest
import allure 
from urls import Urls
from helpers import generate_courier_data

class TestCreateCourier:
    
    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        with allure.step("Генерация данных"):
            payload = generate_courier_data()
        with allure.step("Отправка запроса на создание курьера"):
            response = requests.post(Urls.CREATE_COURIER_URL, data=payload)

        with allure.step("Проверка статус-кода и тела ответа"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}

    @allure.title("Ошибка при создании дубликата курьера")
    def test_create_duplicate_couier_error(self):
        with allure.step("Создание первого курьера"):
            payload = generate_courier_data()
            requests.post(Urls.CREATE_COURIER_URL, data=payload)
        with allure.step("Отправка повторного запроса с теми же данными"):
            response = requests.post(Urls.CREATE_COURIER_URL, data=payload)

        with allure.step("Проверка ошибки 409 и сообщения"):
            assert response.status_code == 409
            assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.title("Успешный логин курьера")
    def test_login_succes(self):
        with allure.step("Подготовка данных для логина"):
            payload = generate_courier_data()
            requests.post(Urls.CREATE_COURIER_URL, data=payload)
        
        with allure.step("Отправка запроса на логин курьера"):
            login_data = {"login": payload["login"], "password": payload["password"]}
            response = requests.post(Urls.LOGIN_COURIER_URL, data=login_data)

        with allure.step("Проверка успешного входа и наличия ID"):
            assert response.status_code == 200
            assert "id" in response.json()
    
    @allure.title("Ошибка логина с неправильным паролем")
    def test_login_with_wrong_password_error(self):
        with allure.step("Подготовка данных с неправильным паролем"):
            payload = generate_courier_data()
            requests.post(Urls.CREATE_COURIER_URL, data=payload)
            payload["password"] = "wrong_password_111"
        
        with allure.step("Отправка запроса с неверным паролем"):
            response = requests.post(Urls.LOGIN_COURIER_URL, data=payload)

        with allure.step("Проверка ошибки 404 и сообщения 'Учетная запись не найдена'"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка при создании курьера: пропущено обязательное поле ({missing_field})")
    @pytest.mark.parametrize("payload, missing_field", [({"password": "123", "firstName": "Arkadiy"}, "login"),
                                                        ({"login": "arkadiy_login", "firstName": "Arkadiy"}, "password")])
    def test_create_courier_missing_fields_error(self, payload, missing_field):
        with allure.step(f"Отправка запроса без поля {missing_field}"):
            response = requests.post(Urls.CREATE_COURIER_URL, data=payload)

        with allure.step("Проверка ошибки 400"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"