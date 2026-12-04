from selenium.webdriver.support.wait import WebDriverWait
from config.settings import BASE_URL, DEFAULT_TIMEOUT


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    def open(self, path=""):
        self.driver.get(f"{BASE_URL}{path}")
        return self

    def is_loaded(self) -> bool:
        raise NotImplementedError("Каждая страница должна реализовать is_loaded()")
