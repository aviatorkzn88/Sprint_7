import requests
from urls import Urls

class CourierApi:
    def create_courier(self, payload):
        return requests.post(f"{Urls.BASE_URL}{Urls.CREATE_COURIER}", json=payload)

    def login_courier(self, login, password):
        payload = {"login": login, "password": password}
        return requests.post(f"{Urls.BASE_URL}{Urls.LOGIN_COURIER}", json=payload)

    def delete_courier(self, courier_id):
        return requests.delete(f"{Urls.BASE_URL}{Urls.DELETE_COURIER}{courier_id}")
