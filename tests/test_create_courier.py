import pytest
import allure
from data import get_courier_payload

@allure.suite("Тесты создания курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    @allure.description("Проверка, что курьера можно создать, код 201 и в теле ok: true")
    def test_create_courier_success(self, courier_api):
        payload = get_courier_payload()
        
        with allure.step("Отправка запроса на создание курьера"):
            response = courier_api.create_courier(payload)
        
        with allure.step("Проверка кода ответа и тела"):
            assert response.status_code == 201
            assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_cannot_create_duplicate_courier(self, courier_api, created_courier):
        existing_courier_data, _ = created_courier
        
        with allure.step("Попытка создать курьера с тем же логином"):
            response = courier_api.create_courier(existing_courier_data)
        
        with allure.step("Проверка ошибки 409"):
            assert response.status_code == 409
            assert response.json()["message"] == "Этот логин уже используется"

    @allure.title("Создание курьера без обязательного поля")
    @pytest.mark.parametrize("field", ["login", "password"])
    def test_create_courier_missing_required_field(self, courier_api, field):
        payload = get_courier_payload()
        payload.pop(field) # Удаляем обязательное поле
        
        with allure.step(f"Создание курьера без поля: {field}"):
            response = courier_api.create_courier(payload)
        
        with allure.step("Проверка ошибки 400"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Ошибка при создании курьера с уже существующим логином")
    def test_create_courier_with_existing_login_error(self, courier_api, created_courier):
        existing_data, _ = created_courier
        
        new_payload = get_courier_payload()
        new_payload["login"] = existing_data["login"]
        
        with allure.step("Создание курьера с занятым логином"):
            response = courier_api.create_courier(new_payload)
            
        with allure.step("Проверка сообщения об ошибке"):
            assert response.status_code == 409
            assert response.json()["message"] == "Этот логин уже используется"
