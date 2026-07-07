class OrderData:

    @staticmethod
    def get_order_payload(color):
        return {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 154",
            "metroStation": "4",
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2026-07-10",
            "comment": "Saske, come back to Konoha",
            "color": color
        }