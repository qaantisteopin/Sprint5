from selenium.webdriver.common.by import By


class MainPageLocators:
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    PASSWORD_SUBMIT_INPUT = (By.NAME, "submitPassword")
    NAME_INPUT = (By.NAME, "name")
    DESCRIPTION_INPUT = (By.XPATH, "//textarea[@name='description']")
    PRICE_INPUT = (By.NAME, "price")
    CATEGORY_DROPDOWN = (
        By.XPATH,
        "//input[@name='category']/following-sibling::button",
    )
    CATEGORY_SPAN = (By.XPATH, "//span[contains(text(), 'Хобби')]")
    CITY_DROPDOWN = (By.XPATH, "//input[@name='city']/following-sibling::button")
    CITY_BUTTON = (By.XPATH, "//button[.//span[text()='Екатеринбург']]")
    RADIO_BUTTON = (
        By.XPATH,
        "//input[@name='condition' and @value='Б/У']/following-sibling::div",
    )
    MARK_AD_BUTTON = (By.XPATH, "//button[contains(text(), 'Разместить объявление')]")
    POST_AD_BUTTON = (By.XPATH, "//button[contains(text(), 'Опубликовать')]")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Создать аккаунт')]")
    PROFILE_NAME_HEADING = (By.CSS_SELECTOR, "h3.profileText.name")
    PROFILE_ICON = (By.CLASS_NAME, "circleSmall")
    POST_AD_NO_AUTH_HEADER = (By.CLASS_NAME, "h1")
    EXIT_BUTTON = (By.CLASS_NAME, "btnSmall")
    LOGIN_REGISTRATION_BUTTON = (
        By.XPATH,
        "//button[contains(text(), 'Вход и регистрация')]",
    )
    LOGIN_BUTTON = (
        By.XPATH,
        "//button[contains(text(), 'Войти')]",
    )
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Нет аккаунта')]")
    ERROR_SPAN = (By.CSS_SELECTOR, "span.input_span__yWPqB")
    ERROR_DIV = (By.CLASS_NAME, "input_inputError__fLUP9")
    PAGINATION = (By.XPATH, "//div[contains(@class, 'pagination_shell')]//p")
    ARROW_NEXT = (By.XPATH, "//button[contains(@class, 'arrowButton--right')]")
    CARD_TITLE_XPATH = (
        By.XPATH,
        "//div[contains(@class, 'card')]//*[contains(text(), '{title}')]",
    )
