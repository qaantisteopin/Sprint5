from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestRegistrationPopUp:

    def test_registration_valid_form_new_user(
        self, open_registration_pop_up, new_user_credentials, used_users
    ):
        browser = open_registration_pop_up
        email = new_user_credentials["email"]
        password = new_user_credentials["password"]
        browser.find_element(By.NAME, "email").send_keys(email)
        browser.find_element(By.NAME, "password").send_keys(password)
        browser.find_element(By.NAME, "submitPassword").send_keys(password)
        browser.find_element(
            By.XPATH, "//button[contains(text(), 'Создать аккаунт')]"
        ).click()
        used_users.append(new_user_credentials)
        wait = WebDriverWait(browser, 10)
        wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "h3.profileText.name"))
        )
        assert browser.find_element(By.CLASS_NAME, "circleSmall").is_displayed()
        exit_button = browser.find_element(By.CLASS_NAME, "btnSmall")
        assert "Выйти" in exit_button.text
        exit_button.click()
