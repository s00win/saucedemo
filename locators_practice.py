"""
Демонстрация поиска элементов на SauceDemo с помощью driver.find_element().
Стратегии сгруппированы по категориям согласно заданию.
Если элемент не найден на текущей странице, в комментарии указано, где его искать.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def find_elements_demo(driver: webdriver.Chrome):
    driver.get("https://www.saucedemo.com/")

    # Основные локаторы (на странице логина)
    # By.ID — поле Username
    driver.find_element(By.ID, "user-name")
    # By.NAME — поле Password
    driver.find_element(By.NAME, "password")
    # By.CLASS_NAME — кнопка Login (класс submit-button)
    driver.find_element(By.CLASS_NAME, "submit-button")
    # By.TAG_NAME — любой input на странице (первый попавшийся)
    driver.find_element(By.TAG_NAME, "input")
    # By.LINK_TEXT — ссылка на Twitter в футере (точный текст)
    driver.find_element(By.LINK_TEXT, "Twitter")
    # By.PARTIAL_LINK_TEXT — та же ссылка, но по части текста
    driver.find_element(By.PARTIAL_LINK_TEXT, "Twit")

    # XPath
    # Поиск по атрибуту
    driver.find_element(By.XPATH, "//input[@id='user-name']")
    # Поиск по точному тексту (заголовок "Swag Labs" на странице логина)
    driver.find_element(By.XPATH, "//div[text()='Swag Labs']")
    # Частичное совпадение атрибута (id содержит 'user')
    driver.find_element(By.XPATH, "//input[contains(@id, 'user')]")
    # Частичное совпадение текста (кнопка содержит 'Login')
    driver.find_element(By.XPATH, "//input[contains(@value, 'Login')]")
    # Поиск по осям XPath
    # ancestor: подняться от кнопки Login до формы
    driver.find_element(By.XPATH, "//input[@id='login-button']/ancestor::form")
    # descendant: найти поле пароля внутри формы
    driver.find_element(By.XPATH, "//form/descendant::input[@id='password']")
    # following: элемент, идущий после поля username (поле password)
    driver.find_element(By.XPATH, "//input[@id='user-name']/following::input[@id='password']")
    # parent: родительский элемент поля ввода (контейнер формы)
    driver.find_element(By.XPATH, "//input[@id='user-name']/parent::div")
    # preceding: элемент перед полем password (поле username)
    driver.find_element(By.XPATH, "//input[@id='password']/preceding::input[@id='user-name']")
    # Условие and: поле username, которое является текстовым input
    driver.find_element(By.XPATH, "//input[@name='user-name' and @type='text']")

    # CSS-селекторы (на странице логина и инвентаря) ---
    # .class (одиночный класс)
    driver.find_element(By.CSS_SELECTOR, ".submit-button")
    # .class1.class2 (элемент с обоими классами)
    driver.find_element(By.CSS_SELECTOR, ".btn.btn_action")
    # .class1 .class2 (вложенный элемент: потомок)
    driver.find_element(By.CSS_SELECTOR, ".login-box .form_group")
    # #id
    driver.find_element(By.CSS_SELECTOR, "#login-button")
    # tagname
    driver.find_element(By.CSS_SELECTOR, "input")
    # tagname.class
    driver.find_element(By.CSS_SELECTOR, "input.input_error")
    # [attribute=value] (точное совпадение)
    driver.find_element(By.CSS_SELECTOR, "[data-test='username']")
    # [attribute~=value] (содержит слово в списке, разделённом пробелами)
    driver.find_element(By.CSS_SELECTOR, "[class~='btn_action']")
    # [attribute|=value] (начинается с value- или равно value)
    # На SauceDemo такого атрибута нет, поэтому пример условный:
    # driver.find_element(By.CSS_SELECTOR, "[class|='btn']")
    # [attribute^=value] (начинается с)
    driver.find_element(By.CSS_SELECTOR, "[id^='user']")
    # [attribute$=value] (заканчивается на)
    driver.find_element(By.CSS_SELECTOR, "[id$='name']")
    # [attribute*=value] (содержит подстроку)
    driver.find_element(By.CSS_SELECTOR, "[id*='user']")

    # Локаторы для страницы инвентаря (после логина) ---
    # Выполним вход, чтобы получить доступ к товарам
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Ждём загрузки страницы инвентаря
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "inventory_list"))
    )

    # Примеры локаторов для товаров
    driver.find_element(By.CLASS_NAME, "inventory_item")  # карточка товара
    driver.find_element(By.CLASS_NAME, "inventory_item_name")  # название
    driver.find_element(By.CLASS_NAME, "inventory_item_price")  # цена
    driver.find_element(By.CSS_SELECTOR, "button[data-test^='add-to-cart']")  # кнопка Add to cart
    # Ссылка на товар (LINK_TEXT)
    driver.find_element(By.LINK_TEXT, "Sauce Labs Backpack")
    # XPath по тексту для названия товара
    driver.find_element(By.XPATH, "//div[text()='Sauce Labs Backpack']")
    # CSS для цены (точное совпадение по data-test)
    driver.find_element(By.CSS_SELECTOR, "[data-test='inventory-item-price']")


if __name__ == "__main__":
    driver = webdriver.Chrome()
    try:
        find_elements_demo(driver)
        print("Все локаторы успешно найдены (или проверены).")
    finally:
        driver.quit()
