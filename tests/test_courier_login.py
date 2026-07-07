import allure
import pytest
import requests
from api_methods.courier_api import CourierApi
from endpoints import Endpoints


class TestCourierLogin:

    @allure.title("Курьер может авторизоваться")
    def test_courier_can_login(self, created_courier):
        response = CourierApi.login_courier(created_courier['login'], created_courier['password'])
        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Авторизация несуществующего пользователя возвращает ошибку")
    def test_login_nonexistent_user_returns_error(self):
        response = CourierApi.login_courier("nonexistent_login_999", "nonexistent_password_999")
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Неверный логин или пароль возвращает ошибку")
    @pytest.mark.parametrize("wrong_field", ["login", "password"])
    def test_login_with_wrong_credential_returns_error(self, wrong_field, valid_credentials):
        valid_credentials[wrong_field] = "wrong_value_999"
        response = CourierApi.login_courier_payload(valid_credentials)
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Отсутствие поля login возвращает ошибку")
    def test_login_without_login_field(self, created_courier):
        # ключа 'login' в теле нет вообще
        credentials = {"password": created_courier['password']}
        response = CourierApi.login_courier_payload(credentials)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.issue("BUG-1", "Сервер зависает при логине без поля password вместо ответа 400")
    @allure.title("Отсутствие поля password вызывает баг (зависание)")
    def test_login_without_password_field(self, created_courier):
        """
        Если ключа 'password' в теле нет вообще,
        сервер не отвечает ~60 секунд и в итоге возвращает 504 вместо 400.
        Подтверждено вручную в Postman.
        """
        credentials = {"login": created_courier['login']}
        response = requests.post(Endpoints.COURIER_LOGIN, json=credentials, timeout=65)
        assert response.status_code == 504

    @allure.title("Пустое значение логина или пароля возвращает ошибку")
    @pytest.mark.parametrize("empty_field", ["login", "password"])
    def test_login_with_empty_field_returns_error(self, empty_field, valid_credentials):
        valid_credentials[empty_field] = ""
        response = CourierApi.login_courier_payload(valid_credentials)
        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"