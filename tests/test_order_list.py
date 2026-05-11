import requests
from urls import Urls

def test_get_orders_list_succes():
    response = requests.get(Urls.ORDERS_URL)
    
    assert response.status_code == 200
    assert "orders" in response.json()
    assert len(response.json()["orders"]) > 0