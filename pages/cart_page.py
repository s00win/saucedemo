from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure


class CartPage(BasePage):
    # Локаторы
    CART_LIST = (By.CLASS_NAME, "cart_list")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button[data-test^='remove']")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def is_loaded(self) -> bool:
        return self.wait.until(lambda d: d.find_element(*self.CART_LIST).is_displayed())

    @allure.step("Получить название первого товара в корзине")
    def get_first_product_name(self) -> str:
        return self.driver.find_elements(*self.PRODUCT_NAMES)[0].text

    @allure.step("Получить цену первого товара в корзине")
    def get_first_product_price(self) -> float:
        price_str = self.driver.find_elements(*self.PRODUCT_PRICES)[0].text
        return float(price_str.replace("$", ""))

    @allure.step("Удалить первый товар из корзины")
    def remove_first_item(self):
        self.driver.find_elements(*self.REMOVE_BUTTON)[0].click()
        return self

    @allure.step("Нажать 'Checkout'")
    def click_checkout(self):
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()
        return self
