import uuid
import random
import re
import time
from locators import MainPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import StaleElementReferenceException


class TestRegistrationPopUp:

    def test_registration_valid_form_new_user(
        self, open_registration_pop_up, new_user_credentials, used_users
    ):
        browser = open_registration_pop_up
        email = new_user_credentials["email"]
        password = new_user_credentials["password"]
        browser.find_element(*MainPageLocators.EMAIL_INPUT).send_keys(email)
        browser.find_element(*MainPageLocators.PASSWORD_INPUT).send_keys(password)
        browser.find_element(*MainPageLocators.PASSWORD_SUBMIT_INPUT).send_keys(
            password
        )
        browser.find_element(*MainPageLocators.CREATE_ACCOUNT_BUTTON).click()
        used_users.append(new_user_credentials)
        wait = WebDriverWait(browser, 10)
        wait.until(
            EC.visibility_of_element_located(MainPageLocators.PROFILE_NAME_HEADING)
        )
        assert browser.find_element(*MainPageLocators.PROFILE_ICON).is_displayed()
        exit_button = browser.find_element(*MainPageLocators.EXIT_BUTTON)
        assert "Выйти" in exit_button.text

    def test_registration_form_with_invalid_mask_email(
        self, open_registration_pop_up, new_user_credentials
    ):
        browser = open_registration_pop_up
        email = "Абырвалг"
        password = new_user_credentials["password"]
        browser.find_element(*MainPageLocators.EMAIL_INPUT).send_keys(email)
        browser.find_element(*MainPageLocators.PASSWORD_INPUT).send_keys(password)
        browser.find_element(*MainPageLocators.PASSWORD_SUBMIT_INPUT).send_keys(
            password
        )
        browser.find_element(*MainPageLocators.CREATE_ACCOUNT_BUTTON).click()
        wait = WebDriverWait(browser, 10)
        error = wait.until(
            EC.visibility_of_element_located(MainPageLocators.ERROR_SPAN)
        )
        error_divs = browser.find_elements(*MainPageLocators.ERROR_DIV)
        assert error.text == "Ошибка"
        for div in error_divs:
            border_color = div.value_of_css_property("border-color")
            assert (
                "255, 105, 114" in border_color
            ), f"Border for {div} is not red: {border_color}"

    def test_registration_form_with_already_existing_user(
        self, open_registration_pop_up, used_users
    ):
        browser = open_registration_pop_up
        email = used_users[0]["email"]
        password = used_users[0]["password"]
        browser.find_element(*MainPageLocators.EMAIL_INPUT).send_keys(email)
        browser.find_element(*MainPageLocators.PASSWORD_INPUT).send_keys(password)
        browser.find_element(*MainPageLocators.PASSWORD_SUBMIT_INPUT).send_keys(
            password
        )
        browser.find_element(*MainPageLocators.CREATE_ACCOUNT_BUTTON).click()
        wait = WebDriverWait(browser, 10)
        error = wait.until(
            EC.visibility_of_element_located(MainPageLocators.ERROR_SPAN)
        )
        error_divs = browser.find_elements(*MainPageLocators.ERROR_DIV)
        assert error.text == "Ошибка"
        for div in error_divs:
            border_color = div.value_of_css_property("border-color")
            assert (
                "255, 105, 114" in border_color
            ), f"Border for {div} is not red: {border_color}"


class TestMainPage:
    def test_login_user(self, login):
        browser = login
        wait = WebDriverWait(browser, 10)
        wait.until(
            EC.visibility_of_element_located(MainPageLocators.PROFILE_NAME_HEADING)
        )
        assert browser.find_element(*MainPageLocators.PROFILE_ICON).is_displayed()
        exit_button = browser.find_element(*MainPageLocators.EXIT_BUTTON)
        assert "Выйти" in exit_button.text

    def test_logout_user(self, login):
        browser = login
        wait = WebDriverWait(browser, 10)
        wait.until(
            EC.visibility_of_element_located(MainPageLocators.PROFILE_NAME_HEADING)
        )
        browser.find_element(*MainPageLocators.EXIT_BUTTON).click()
        login_registration_button = wait.until(
            EC.element_to_be_clickable(MainPageLocators.LOGIN_REGISTRATION_BUTTON)
        )
        assert login_registration_button.text == "Вход и регистрация"
        assert not browser.find_elements(*MainPageLocators.PROFILE_ICON)
        assert not browser.find_elements(*MainPageLocators.EXIT_BUTTON)

    def test_post_ad_without_auth(self, browser):
        browser.get("https://qa-desk.stand.praktikum-services.ru/")
        browser.find_element(*MainPageLocators.MARK_AD_BUTTON).click()
        header = browser.find_element(*MainPageLocators.POST_AD_NO_AUTH_HEADER)
        assert header.text == "Чтобы разместить объявление, авторизуйтесь"

    def test_post_ad(self, login):
        browser = login
        wait = WebDriverWait(browser, 10)
        for _ in range(3):
            try:
                wait.until(
                    EC.element_to_be_clickable(MainPageLocators.MARK_AD_BUTTON)
                ).click()
                break
            except StaleElementReferenceException:
                continue
        name = f"name_{uuid.uuid4().hex[:8]}"
        browser.find_element(*MainPageLocators.NAME_INPUT).send_keys(name)
        browser.find_element(*MainPageLocators.CATEGORY_DROPDOWN).click()
        category_option = wait.until(
            EC.visibility_of_element_located((MainPageLocators.CATEGORY_SPAN))
        )
        category_option.click()
        wait.until(EC.element_to_be_clickable(MainPageLocators.RADIO_BUTTON)).click()
        browser.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        browser.find_element(*MainPageLocators.CITY_DROPDOWN).click()
        city_option = wait.until(
            EC.element_to_be_clickable(MainPageLocators.CITY_BUTTON)
        )
        city_option.click()
        browser.find_element(*MainPageLocators.DESCRIPTION_INPUT).send_keys(
            f"description_{uuid.uuid4().hex[:8]}"
        )
        browser.find_element(*MainPageLocators.PRICE_INPUT).send_keys(
            str(random.randint(1, 1000))
        )
        browser.find_element(*MainPageLocators.POST_AD_BUTTON).click()
        browser.get("https://qa-desk.stand.praktikum-services.ru/profile")
        pagination_text = wait.until(
            EC.presence_of_element_located(MainPageLocators.PAGINATION)
        ).text
        total = list(map(int, re.findall(r"\d+", pagination_text)))[1]
        results = []
        for _ in range(total - 1):
            found = browser.find_elements(
                MainPageLocators.CARD_TITLE_XPATH[0],
                MainPageLocators.CARD_TITLE_XPATH[1].format(title=name),
            )
            results.append(bool(found))
            wait.until(EC.element_to_be_clickable(MainPageLocators.ARROW_NEXT)).click()
        assert any(
            results
        ), f"Карточка с названием '{name}' не найдена ни на одной странице!"
