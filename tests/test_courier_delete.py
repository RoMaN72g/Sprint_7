import allure
from api_methods.courier_api import CourierApi

class TestCourierDelete:

    @allure.title("Курьера можно удалить")
    def test_delete_courier_success(self, created_courier):
        response = CourierApi.delete_courier(created_courier['id'])
        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.issue("BUG-3","Расхождение с документацией: удаление без id возвращает 404 'Not Found.' вместо 400 'Недостаточно данных для удаления курьера'")
    @allure.title("Курьера можно удалить")
    def test_delete_courier_without_id_returns_error(self):
        response = CourierApi.delete_courier("")
        assert response.status_code == 404
        assert response.json()["message"] == "Not Found."

    @allure.title("Удаление несуществующего курьера возвращает ошибку")
    def test_delete_courier_with_nonexistent_id_returns_error(self):
        response = CourierApi.delete_courier("99999999")
        assert response.status_code == 404
        assert response.json()["message"] == "Курьера с таким id нет."

