import requests
import pytest
from urls import Urls
from helpers import register_new_courier_and_return_login_password

class TestLoginCourier:
    def test_login_succes(self):
        creds = register_new_courier_and_return_login_password()
        payload = {"login": creds[0],
                   "password": creds[1]}
        response = requests.post(Urls.LOGIN_COURIER_URL, data=payload)

        assert response.status_code == 200
        assert "id" in response.json()

    def test_login_with_field_error(self):
        payload = {"login": "random_login"}
        response = requests.post(Urls.LOGIN_COURIER_URL, data=payload)

        assert response.status_code == 504

    def test_login_wrong_credentials_error(self):
        payload = {"login": "no_user_1212",
                   "password": "no_pasword_1212"}
        response = requests.post(Urls.LOGIN_COURIER_URL, data=payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    