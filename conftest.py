import pytest
from api_methods.courier_api import CourierApi
from data.generation import DataGenerator as DG
from api_methods.orders_api import OrdersApi
from data.order_data import OrderData


@pytest.fixture
def created_courier():
    login, password, first_name = DG.register_new_courier_and_return_login_password()

    login_response = CourierApi.login_courier(login, password)
    courier_id = login_response.json()["id"]

    yield {
        "login": login,
        "password": password,
        "id": courier_id
    }

    CourierApi.delete_courier(courier_id)


@pytest.fixture
def courier_payload():
    payload = DG.get_base_payload()
    yield payload
    login_response = CourierApi.login_courier(payload['login'], payload['password'])
    courier_id = login_response.json()["id"]
    CourierApi.delete_courier(courier_id)


@pytest.fixture
def valid_credentials(created_courier):
    return {
        "login": created_courier['login'],
        "password": created_courier['password']
    }

@pytest.fixture
def created_order():
    payload = OrderData.get_order_payload([])
    create_response = OrdersApi.create_order(payload)
    track = create_response.json()["track"]

    order_response = OrdersApi.get_order_by_track(track)
    order_id = order_response.json()["order"]["id"]

    yield order_id

    OrdersApi.cancel_order(track)