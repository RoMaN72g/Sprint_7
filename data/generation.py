import requests
from endpoints import Endpoints
import random
import string

class DataGenerator:

    @staticmethod
    def generate_random_string(length):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for _ in range(length))

    @staticmethod
    def get_base_payload():
        # Метод только собирает чистый текстовый словарь (без сети)
        return {
            "login": DataGenerator.generate_random_string(10),
            "password": DataGenerator.generate_random_string(10),
            "firstName": DataGenerator.generate_random_string(10)
        }

    @staticmethod
    def register_new_courier_and_return_login_password():
        # Метод генерирует данные, САМ отправляет запрос на сервер и проверяет код 201
        login_pass = []

        # Вызываем первый метод, чтобы получить готовый словарь с данными
        payload = DataGenerator.get_base_payload()

        # Шлем реальный запрос на сервер Яндекса
        response = requests.post(Endpoints.COURIER_CREATE, json=payload)

        # Проверяем, что курьер создался на самом деле
        if response.status_code == 201:
            login_pass.append(payload["login"])
            login_pass.append(payload["password"])
            login_pass.append(payload["firstName"])

        return login_pass
