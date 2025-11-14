import pytest
import uuid
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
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
    return []


@pytest.fixture(scope="function")
def open_registration_pop_up(browser):
    browser.get("https://qa-desk.stand.praktikum-services.ru/")
    browser.find_element(
        By.XPATH, "//button[contains(text(), 'Вход и регистрация')]"
    ).click()
    wait = WebDriverWait(browser, 10)
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(), 'Нет аккаунта')]")
        )
    )
    browser.find_element(By.XPATH, "//button[contains(text(), 'Нет аккаунта')]").click()
    print("Фикстура работает")
    yield browser
