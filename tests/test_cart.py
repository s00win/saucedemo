from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestCart:
    def test_add_to_cart_and_verify(self, browser):
        """Проверка, что товар и его цена в корзине совпадают с карточкой товара."""
        driver = browser
        wait = WebDriverWait(driver, 10)

        # Авторизация
        driver.get("https://www.saucedemo.com/")
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        # Ждём загрузки страницы инвентаря
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_list")))

        # Запоминаем данные первого товара (название и цену)
        first_item = driver.find_element(By.CLASS_NAME, "inventory_item")
        item_name_on_inventory = first_item.find_element(By.CLASS_NAME, "inventory_item_name").text
        item_price_on_inventory = first_item.find_element(By.CLASS_NAME, "inventory_item_price").text

        # Добавляем первый товар в корзину
        first_item.find_element(By.TAG_NAME, "button").click()

        # Переходим в корзину
        driver.find_element(By.ID, "shopping_cart_container").click()
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "cart_list")))

        # Получаем данные товара в корзине
        cart_item = driver.find_element(By.CLASS_NAME, "cart_item")
        item_name_in_cart = cart_item.find_element(By.CLASS_NAME, "inventory_item_name").text
        item_price_in_cart = cart_item.find_element(By.CLASS_NAME, "inventory_item_price").text

        # Проверки
        assert item_name_in_cart == item_name_on_inventory, (
            f"Название в корзине ({item_name_in_cart}) не совпадает с названием на странице товаров ({item_name_on_inventory})"
        )
        assert item_price_in_cart == item_price_on_inventory, (
            f"Цена в корзине ({item_price_in_cart}) не совпадает с ценой на странице товаров ({item_price_on_inventory})"
        )
