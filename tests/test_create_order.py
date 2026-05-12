import pytest
import requests
import allure
from urls import Urls

class TestCreateOrder:

    @allure.title("Создание заказа с различными цветами: {color}")
    @pytest.mark.parametrize('color', [["BLACK"], ["GREY"], ["BLACK", "GREY"], []])
    def test_create_order_with_different_collors(self, color):
        payload = {"firstName": "Arcadiy",
                   "lastName": "Parovoz",
                   "address": "konoha, 142",
                   "metroStation": 4,
                   "phone": "+7 800 355 35 35",
                   "rentTime": 5,
                   "deliveryDate": "2026-05-12",
                   "comment": "Saske, come back to Konoha",
                   "color": color}
        
        with allure.step(f"Отправка запроса на создание заказа с цветом {color}"):
            response = requests.post(Urls.ORDERS_URL, json=payload)

        with allure.step("Проверка получения номера токена"):
            assert response.status_code == 201
            assert "track" in response.json()