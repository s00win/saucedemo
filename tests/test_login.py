import pytest
import allure
from models.user import User


@allure.feature("Авторизация")
class TestLogin:

    @allure.title("Успешный вход с валидными кредами")
    def test_successful_login(self, browser, auth_steps, standard_user):
        inventory = auth_steps.login_as(standard_user)
        assert inventory.is_loaded(), "Не удалось войти в систему"

    @allure.title("Ошибка при невалидных кредах")
    @pytest.mark.parametrize("user", [
        User(username="invalid_user", password="secret_sauce"),
        User(username="standard_user", password="wrong_pass"),
    ])
    def test_invalid_login(self, browser, user):
        from pages.login_page import LoginPage
        page = LoginPage(browser).open()
        page.login(user)
        assert "Username and password do not match" in page.get_error_message()

    @allure.title("Блокировка заблокированного пользователя")
    def test_locked_out_user(self, browser, locked_user):
        from pages.login_page import LoginPage
        page = LoginPage(browser).open()
        page.login(locked_user)
        assert "Sorry, this user has been locked out" in page.get_error_message()
