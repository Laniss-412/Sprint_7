import requests
import allure
from urls import Urls

class TestOrderList:

    @allure.title("Успешное получение списка заказов")
    def test_get_orders_list_succes(self):
        with allure.step("Отправка GET-запроса на получения списка всех заказов"):
            response = requests.get(Urls.ORDERS_URL)
    
        with allure.step("Проверка статус кода и наличие заказов в списке заказов"):
            assert response.status_code == 200
            assert "orders" in response.json()
            assert len(response.json()["orders"]) > 0