import requests
from urls import Urls

class OrderApi:
    def create_order(self, payload):
        return requests.post(f"{Urls.BASE_URL}{Urls.ORDERS}", json=payload)

    def get_orders_list(self):
        return requests.get(f"{Urls.BASE_URL}{Urls.ORDERS}")
