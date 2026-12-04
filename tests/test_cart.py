import allure
import pytest


@allure.feature("Корзина")
class TestCart:

    @allure.title("Проверка добавленного товара в корзине")
    def test_added_item_in_cart(self, browser, auth_steps, standard_user):
        # Авторизуемся и попадаем на Inventory
        inventory = auth_steps.login_as(standard_user)

        # Запоминаем данные первого товара (используя методы страницы)
        expected_name = inventory.get_first_product_name()
        expected_price = inventory.get_first_product_price()

        # Добавляем в корзину и переходим в нее
        cart = inventory.add_to_cart(0).go_to_cart()

        # Проверяем, что данные в корзине совпадают
        with allure.step("Проверка названия товара"):
            assert cart.get_first_product_name() == expected_name, "Название не совпадает"

        with allure.step("Проверка цены товара"):
            assert cart.get_first_product_price() == expected_price, "Цена не совпадает"

    @allure.title("Удаление товара из корзины")
    def test_remove_from_cart(self, browser, auth_steps, standard_user):
        inventory = auth_steps.login_as(standard_user)
        cart = inventory.add_to_cart(0).go_to_cart()

        # Удаляем товар
        cart.remove_first_item()

        # Проверяем, что список товаров пуст
        assert len(cart.driver.find_elements(*cart.PRODUCT_NAMES)) == 0, "Товар не удалился из корзины"
