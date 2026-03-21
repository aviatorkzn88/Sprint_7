import pytest
import allure
from api.courier_api import CourierApi
from api.order_api import OrderApi # Импортируем новый класс
from data import get_courier_payload

@pytest.fixture
def courier_api():
    return CourierApi()

@pytest.fixture
def order_api():
    return OrderApi()

@pytest.fixture
def created_courier(courier_api):
    courier_data = get_courier_payload()
    
    with allure.step("Создание курьера для теста"):
        response = courier_api.create_courier(courier_data)
        courier_id = None
        if response.status_code == 201:
            login_response = courier_api.login_courier(courier_data["login"], courier_data["password"])
            courier_id = login_response.json().get("id")
    
    yield courier_data, courier_id
    
    if courier_id:
        with allure.step(f"Удаление курьера с id {courier_id}"):
            courier_api.delete_courier(courier_id)
