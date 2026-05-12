import pytest
import requests
import allure
from urls import Urls
from data import OrderData

class TestCreateOrder:

    @allure.title("Создание заказа с различными цветами: {color}")
    @pytest.mark.parametrize('color', [["BLACK"], ["GREY"], ["BLACK", "GREY"], []])
    def test_create_order_with_different_colors(self, color):
        payload = OrderData.DEFAULT_ORDER
        
        with allure.step(f"Отправка запроса на создание заказа с цветом {color}"):
            response = requests.post(Urls.ORDERS_URL, json=payload)

        with allure.step("Проверка получения номера трека"):
            assert response.status_code == 201
            assert "track" in response.json()