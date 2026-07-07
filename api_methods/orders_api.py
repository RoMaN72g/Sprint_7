import requests
from endpoints import Endpoints
from data.order_data import OrderData


class OrdersApi:

    @staticmethod
    def create_order(payload):
        return requests.post(Endpoints.ORDERS, json=payload)

    @staticmethod
    def cancel_order(track):
        return requests.put(Endpoints.ORDERS_CANCEL, params={"track": track})

    @staticmethod
    def create_and_cancel_order(color):
        payload = OrderData.get_order_payload(color)
        response = OrdersApi.create_order(payload)
        track = response.json()["track"]
        OrdersApi.cancel_order(track)
        return response

    @staticmethod
    def get_orders_list():
        return requests.get(Endpoints.ORDERS, timeout=30)

    @staticmethod
    def get_order_by_track(track):
        return requests.get(Endpoints.ORDERS_TRACK, params={"t": track}, timeout=10)

    @staticmethod
    def accept_order(order_id, courier_id):
        return requests.put(f"{Endpoints.ORDERS_ACCEPT}/{order_id}", params={"courierId": courier_id}, timeout=10)

    @staticmethod
    def accept_order_without_courier_id(order_id):
        return requests.put(f"{Endpoints.ORDERS_ACCEPT}/{order_id}", timeout=10)

    @staticmethod
    def accept_order_without_order_id(courier_id):
        return requests.put(Endpoints.ORDERS_ACCEPT, params={"courierId": courier_id}, timeout=10)

    # orders_api.py — добавь

    @staticmethod
    def create_order_and_get_by_track():
        payload = OrderData.get_order_payload([])
        create_response = OrdersApi.create_order(payload)
        track = create_response.json()["track"]

        track_response = OrdersApi.get_order_by_track(track)

        OrdersApi.cancel_order(track)
        return track_response

    @staticmethod
    def get_order_by_track_without_track():
        return requests.get(Endpoints.ORDERS_TRACK, timeout=10)