import allure
from pages.inventory_page import InventoryPage


@allure.feature("Каталог товаров")
class TestInventory:

    @allure.title("Отображение списка товаров")
    def test_inventory_displayed(self, browser, auth_steps, standard_user):
        inventory = auth_steps.login_as(standard_user)
        assert len(inventory.driver.find_elements(*InventoryPage.PRODUCT_NAMES)) == 6

    @allure.title("Добавление товара в корзину")
    def test_add_to_cart(self, browser, auth_steps, standard_user):
        inventory = auth_steps.login_as(standard_user)
        inventory.add_to_cart(0)  # Chain of Invocations
        cart = inventory.go_to_cart()
        assert cart.is_loaded()

    @allure.title("Сортировка по цене (возрастание)")
    def test_sort_by_price_asc(self, browser, auth_steps, standard_user):
        # здесь реализация клика по дропдауну и проверки, что первая цена <= последней
        pass

    @allure.title("Сортировка по цене (убывание)")
    def test_sort_by_price_desc(self, browser, auth_steps, standard_user):
        pass
