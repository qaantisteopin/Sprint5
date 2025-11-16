import pytest
import uuid
from locators import MainPageLocators
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture()
def browser():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


@pytest.fixture
def new_user_credentials():
    email = f"test_{uuid.uuid4().hex[:8]}@example.com"
    password = f"pass_{uuid.uuid4().hex[:8]}"
    return {"email": email, "password": password}


@pytest.fixture(scope="session")
def used_users():
    return [{"email": "shlomo1@test.com", "password": "111111"}]


@pytest.fixture(scope="function")
def open_registration_pop_up(browser):
    browser.get("https://qa-desk.stand.praktikum-services.ru/")
    browser.find_element(*MainPageLocators.LOGIN_REGISTRATION_BUTTON).click()
    wait = WebDriverWait(browser, 10)
    wait.until(EC.element_to_be_clickable(MainPageLocators.NO_ACCOUNT_BUTTON))
    browser.find_element(*MainPageLocators.NO_ACCOUNT_BUTTON).click()
    yield browser


@pytest.fixture(scope="function")
def login(browser, used_users):
    email = used_users[0]["email"]
    password = used_users[0]["password"]
    browser.get("https://qa-desk.stand.praktikum-services.ru/")
    browser.find_element(*MainPageLocators.LOGIN_REGISTRATION_BUTTON).click()
    wait = WebDriverWait(browser, 10)
    wait.until(EC.element_to_be_clickable(MainPageLocators.NO_ACCOUNT_BUTTON))
    browser.find_element(*MainPageLocators.EMAIL_INPUT).send_keys(email)
    browser.find_element(*MainPageLocators.PASSWORD_INPUT).send_keys(password)
    browser.find_element(*MainPageLocators.LOGIN_BUTTON).click()
    yield browser
