import allure

@allure.suite("Тесты получения списка заказов")
class TestListOrders:

    @allure.title("Получение полного списка заказов")
    @allure.description("Проверка, что ручка возвращает 200 OK и массив объектов в поле orders")
    def test_get_orders_list_returns_success(self, order_api):
        with allure.step("Отправка GET запроса на /api/v1/orders"):
            response = order_api.get_orders_list()
        
        with allure.step("Проверка статус-кода 200"):
            assert response.status_code == 200
            
        with allure.step("Проверка, что поле 'orders' содержит список"):
            orders_data = response.json().get("orders")
            assert isinstance(orders_data, list)
            assert len(orders_data) > 0  # Проверяем, что список не пустой
