from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    """Page Object для страницы логина Saucedemo."""

    # Локаторы элементов (Page Elements)
    USERNAME_INPUT = (By.ID, 'user-name')
    PASSWORD_INPUT = (By.ID, 'password')
    LOGIN_BUTTON = (By.ID, 'login-button')
    ERROR_MESSAGE_CONTAINER = (By.CSS_SELECTOR, '[data-test="error"]')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def load(self):
        """Загружает страницу логина."""
        self.driver.get("https://www.saucedemo.com/")
        return self

    def is_page_loaded(self):
        """Проверяет, загружена ли страница логина."""
        try:
            self.wait.until(EC.visibility_of_element_located(self.LOGIN_BUTTON))
            return True
        except:
            return False

    def enter_username(self, username: str):
        """Вводит имя пользователя."""
        element = self.wait.until(EC.element_to_be_clickable(self.USERNAME_INPUT))
        element.clear()
        element.send_keys(username)
        return self

    def enter_password(self, password: str):
        """Вводит пароль."""
        element = self.wait.until(EC.element_to_be_clickable(self.PASSWORD_INPUT))
        element.clear()
        element.send_keys(password)
        return self

    def click_login(self):
        """Нажимает кнопку Login."""
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()

    def get_error_message(self) -> str:
        """Возвращает текст сообщения об ошибке, если оно есть."""
        try:
            element = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE_CONTAINER))
            return element.text
        except:
            return ""

    def login(self, username: str, password: str):
        """Выполняет полный процесс логина."""
        self.enter_username(username).enter_password(password).click_login()

    def get_current_url(self) -> str:
        """Возвращает текущий URL."""
        return self.driver.current_url