import pytest
import allure
from data import get_order_payload

@allure.suite("Тесты создания заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с различными вариантами цветов")
    @allure.description("Проверка, что можно выбрать один цвет, оба или ни одного. Код 201 + track в ответе.")
    @pytest.mark.parametrize("colors", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_color_selection(self, order_api, colors):
        # Подготовка данных заказа с учетом выбранных цветов
        payload = get_order_payload(colors)
        
        with allure.step(f"Отправка запроса POST /api/v1/orders с цветами: {colors}"):
            response = order_api.create_order(payload)
        
        with allure.step("Проверка статус-кода 201"):
            assert response.status_code == 201
            
        with allure.step("Проверка, что в теле ответа есть track"):
            response_body = response.json()
            assert "track" in response_body
            assert isinstance(response_body["track"], int)
