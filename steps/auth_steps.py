import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


class AuthSteps:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Войти как {user}")
    def login_as(self, user) -> InventoryPage:
        login_page = LoginPage(self.driver).open()
        login_page.is_loaded()
        login_page.login(user)

        inventory_page = InventoryPage(self.driver)
        inventory_page.is_loaded()
        return inventory_page
