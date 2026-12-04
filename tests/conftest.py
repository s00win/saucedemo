import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from models.user import User
from steps.auth_steps import AuthSteps


@pytest.fixture
def browser():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture
def auth_steps(browser):
    return AuthSteps(browser)


@pytest.fixture
def standard_user():
    return User(username="standard_user", password="secret_sauce")


@pytest.fixture
def locked_user():
    return User(username="locked_out_user", password="secret_sauce")
