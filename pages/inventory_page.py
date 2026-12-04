from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import allure


class InventoryPage(BasePage):
    INVENTORY_LIST = (By.CLASS_NAME, "inventory_list")
    CART_BUTTON = (By.ID, "shopping_cart_container")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")

    def is_loaded(self) -> bool:
        self.wait.until(EC.visibility_of_element_located(self.INVENTORY_LIST))
        return True

    @allure.step("Добавить в корзину товар с индексом {index}")
    def add_to_cart(self, index: int):
        buttons = self.wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "button[data-test^='add-to-cart']"))
        )
        buttons[index].click()
        return self

    @allure.step("Перейти в корзину")
    def go_to_cart(self):
        self.driver.find_element(*self.CART_BUTTON).click()
        from pages.cart_page import CartPage
        cart_page = CartPage(self.driver)
        cart_page.is_loaded()
        return cart_page

    @allure.step("Получить название первого товара на странице")
    def get_first_product_name(self) -> str:
        return self.driver.find_elements(*self.PRODUCT_NAMES)[0].text

    @allure.step("Получить цену первого товара на странице")
    def get_first_product_price(self) -> float:
        price_str = self.driver.find_elements(*self.PRODUCT_PRICES)[0].text
        return float(price_str.replace("$", ""))
