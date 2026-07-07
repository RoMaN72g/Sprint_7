from api_methods.courier_api import CourierApi
from data.generation import DataGenerator as DG
import pytest
import allure

class TestCourierApi:

    @allure.title("Курьера можно создать")
    def test_add_courier(self, courier_payload):
        response = CourierApi.add_courier(courier_payload)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух курьеров с одинаковым логином")
    def test_create_duplicate_courier_returns_error(self, courier_payload):
        first_response = CourierApi.add_courier(courier_payload)
        second_response = CourierApi.add_courier(courier_payload)
        assert first_response.status_code == 201
        assert first_response.json() == {"ok": True}
        assert second_response.status_code == 409
        assert second_response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.title("Нельзя создать курьера без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_without_required_field(self, missing_field):
        payload = DG.get_base_payload()
        del payload[missing_field]
        response = CourierApi.add_courier(payload)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"



