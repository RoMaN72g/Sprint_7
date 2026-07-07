import pytest
import allure
from api_methods.orders_api import OrdersApi


class TestOrdersCreate:

    @allure.title("Заказ можно создать с любым цветом или без него")
    @pytest.mark.parametrize("color", [[], ["BLACK"], ["GREY"], ["BLACK", "GREY"]])
    def test_create_order_with_color(self, color):
        response = OrdersApi.create_and_cancel_order(color)
        assert response.status_code == 201
        assert "track" in response.json()

class TestOrdersList:

    @allure.title("Список заказов возвращается корректно")
    def test_get_orders_list_returns_orders(self):
        response = OrdersApi.get_orders_list()
        assert response.status_code == 200
        assert "orders" in response.json()

class TestOrdersAccept:

    @allure.title("Заказ можно принять")
    def test_accept_order_success(self, created_courier, created_order):
        response = OrdersApi.accept_order(created_order, created_courier['id'])
        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.issue("BUG-2","Расхождение с документацией: без id заказа сервер возвращает 404 'Not Found.' вместо 400 'Недостаточно данных для поиска'")
    @allure.title("Отсутствие id заказа возвращает ошибку")
    def test_accept_order_without_order_id_returns_error(self, created_courier):
        """
        По документации ожидался 400 с сообщением "Недостаточно данных для поиска".
        Фактически сервер возвращает 404 "Not Found." Подтверждено вручную в Postman.
        """
        response = OrdersApi.accept_order_without_order_id(created_courier['id'])
        assert response.status_code == 404
        assert response.json()["message"] == "Not Found."

    @allure.title("Отсутствие courierId возвращает ошибку")
    def test_accept_order_without_courier_id_returns_error(self, created_order):
        response = OrdersApi.accept_order_without_courier_id(created_order)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для поиска"

    @allure.title("Неверный id заказа возвращает ошибку")
    def test_accept_order_with_wrong_order_id_returns_error(self, created_courier):
        response = OrdersApi.accept_order(999999999, created_courier['id'])
        assert response.status_code == 404
        assert response.json()["message"] == "Заказа с таким id не существует"

    @allure.title("Неверный courierId возвращает ошибку")
    def test_accept_order_with_wrong_courier_id_returns_error(self, created_order):
        response = OrdersApi.accept_order(created_order, 999999999)
        assert response.status_code == 404
        assert response.json()["message"] == "Курьера с таким id не существует"

class TestOrdersTrack:

    @allure.title("Заказ можно получить по номеру")
    def test_get_order_by_track_success(self):
        response = OrdersApi.create_order_and_get_by_track()
        assert response.status_code == 200
        assert "order" in response.json()

    @allure.title("Запрос без номера заказа возвращает ошибку")
    def test_get_order_by_track_without_track_returns_error(self):
        response = OrdersApi.get_order_by_track_without_track()
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для поиска"

    @allure.title("Запрос с несуществующим номером возвращает ошибку")
    def test_get_order_by_track_nonexistent_returns_error(self):
        response = OrdersApi.get_order_by_track(999999999)
        assert response.status_code == 404
        assert response.json()["message"] == "Заказ не найден"