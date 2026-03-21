import pytest
import allure

@allure.suite("Тесты авторизации курьера")
class TestLoginCourier:

    @allure.title("Успешная авторизация")
    @allure.description("Проверка, что при верных данных возвращается 200 и id курьера")
    def test_login_success(self, courier_api, created_courier):
        courier_data, _ = created_courier
        
        with allure.step("Запрос на авторизацию с валидными данными"):
            response = courier_api.login_courier(
                courier_data["login"], 
                courier_data["password"]
            )
        
        with allure.step("Проверка кода 200 и наличия 'id'"):
            assert response.status_code == 200
            assert "id" in response.json()

    @allure.title("Ошибка: отсутствие обязательных полей")
    @pytest.mark.parametrize("login, password", [
        ("", "1234"),         # Пустой логин
        ("ninja_test", ""),   # Пустой пароль
        (None, "1234")        # Логин отсутствует
    ])
    def test_login_missing_fields_error(self, courier_api, login, password):
        with allure.step(f"Запрос на авторизацию с неполными данными: {login}/{password}"):
            response = courier_api.login_courier(login, password)
        
        with allure.step("Проверка кода 400 и сообщения об ошибке"):
            assert response.status_code == 400
            assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Ошибка: несуществующая пара логин-пароль")
    def test_login_wrong_credentials_error(self, courier_api):
        with allure.step("Запрос с вымышленными данными"):
            response = courier_api.login_courier("non_existent_user_xyz", "wrong_pass_123")
        
        with allure.step("Проверка кода 404 и сообщения об ошибке"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Ошибка: авторизация с неверным паролем")
    def test_login_wrong_password_only(self, courier_api, created_courier):
        courier_data, _ = created_courier
        
        with allure.step("Запрос с верным логином, но ошибочным паролем"):
            response = courier_api.login_courier(
                courier_data["login"], 
                "invalid_password_999"
            )
        
        with allure.step("Проверка кода 404"):
            assert response.status_code == 404
            assert response.json()["message"] == "Учетная запись не найдена"
