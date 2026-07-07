import requests
from endpoints import Endpoints
from data.generation import DataGenerator as DG

class CourierApi:
    @staticmethod
    def add_courier(payload):
        response = requests.post(Endpoints.COURIER_CREATE, json=payload)
        return response

    @staticmethod
    def login_courier(login, password):
        return requests.post(Endpoints.COURIER_LOGIN, json={"login": login, "password": password})

    @staticmethod
    def login_courier_payload(payload):
        return requests.post(Endpoints.COURIER_LOGIN, json=payload, timeout=10)

    @staticmethod
    def delete_courier(courier_id):
        return requests.delete(f"{Endpoints.COURIER_DELETE}{courier_id}")

    