from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage
import allure


class LoginPage(BasePage):
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MSG = (By.CSS_SELECTOR, "h3[data-test='error']")

    def is_loaded(self) -> bool:
        return self.wait.until(lambda d: d.find_element(*self.LOGIN_BUTTON).is_displayed())

    @allure.step("Авторизация с логином {user}")
    def login(self, user) -> InventoryPage:
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(user.username)
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(user.password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()
        return self

    def get_error_message(self) -> str:
        return self.driver.find_element(*self.ERROR_MSG).text
