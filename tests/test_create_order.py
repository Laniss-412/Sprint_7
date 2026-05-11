import pytest
import requests
from urls import Urls

class TestCreateOrder:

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
        
        response = requests.post(Urls.ORDERS_URL, json=payload)

        assert response.status_code == 201
        assert "track" in response.json()