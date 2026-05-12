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
        response = requests.post(Urls.CREATE_COURIER_URL, data=payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Ошибка при создании дубликата курьера")
    def test_create_duplicate_couier_error(self):
        creds = register_new_courier_and_return_login_password()
        payload = {"login": creds[0],
                   "password": creds[1],
                   "firstName": creds[2]}
        response = requests.post(Urls.CREATE_COURIER_URL, data=payload)

        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.title("Успешный логин курьера")
    def test_login_succes(self):
        creds = register_new_courier_and_return_login_password()
        payload = {"login": creds[0],
                   "password": creds[1]}
        
        response = requests.post(Urls.LOGIN_COURIER_URL, data=payload)

        assert response.status_code == 200
        assert "id" in response.json()
    
    @allure.title("Ошибка логина с неправильным паролем")
    def test_login_with_wrong_password_error(self):
        creds = register_new_courier_and_return_login_password()
        payload = {"login": creds[0],
                   "password": "wrong_password_143"}
        response = requests.post(Urls.LOGIN_COURIER_URL, data=payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка при создании курьера без логина")
    def test_create_courier_with_login_error(self):
        payload = {"password": "12345677889",
                   "firstName": "Arkadiy"}
        response = requests.post(Urls.CREATE_COURIER_URL, data=payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"