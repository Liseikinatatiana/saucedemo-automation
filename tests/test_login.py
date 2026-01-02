import pytest
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage

@allure.epic("Авторизация на Saucedemo")
@allure.feature("Функциональность логина")
class TestLogin:

    @allure.title("Успешный логин стандартного пользователя")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_successful_login(self, browser):
        with allure.step("1. Открыть страницу логина"):
            login_page = LoginPage(browser).load()
            assert login_page.is_page_loaded(), "Страница логина не загрузилась"

        with allure.step("2. Ввести валидные учетные данные"):
            login_page.login("standard_user", "secret_sauce")
   
        with allure.step("3. Проверить успешный редирект"):
            assert "inventory" in login_page.get_current_url().lower(), f"Неверный URL после логина: {login_page.get_current_url()}"
            #assert "inventory" in browser.title.lower(), f"Заголовок страницы не содержит 'inventory': {browser.title}"

    @allure.title("Логин с неверным паролем")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_wrong_password(self, browser):
        login_page = LoginPage(browser).load()
        login_page.login("standard_user", "wrong_password")

        error_text = login_page.get_error_message()
        assert "Username and password do not match" in error_text, f"Ожидалось сообщение о неверном пароле, но получено: {error_text}"

    @allure.title("Логин заблокированного пользователя")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_locked_out_user(self, browser):
        login_page = LoginPage(browser).load()
        login_page.login("locked_out_user", "secret_sauce")

        error_text = login_page.get_error_message()
        assert "Sorry, this user has been locked out" in error_text, f"Ожидалось сообщение о блокировке, но получено: {error_text}"

    @allure.title("Логин с пустыми полями")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_empty_fields(self, browser):
        login_page = LoginPage(browser).load()
        login_page.click_login()
        # Нажатие кнопки без ввода данных
   
        error_text = login_page.get_error_message()
        assert "Username is required" in error_text, f"Ожидалось сообщение о необходимости имени пользователя, но получено: {error_text}"

    @allure.title("Логин пользователя performance_glitch_user с проверкой задержки")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_performance_glitch_user(self, browser):
        import time
        start_time = time.time()

        login_page = LoginPage(browser).load()
        # Увеличиваем явное ожидание для пользователя с задержками
        login_page.wait = WebDriverWait(browser, 15)
        login_page.login("performance_glitch_user", "secret_sauce")

        end_time = time.time()
        load_time = end_time - start_time

        assert "inventory" in login_page.get_current_url().lower(), f"Неверный URL после логина: {login_page.get_current_url()}"
        allure.attach(f"Время загрузки страницы: {load_time:.2f} секунд", name="page_load_time")
        # Нестрогая проверка на задержку (может быть изменена)
        assert load_time < 10.0, f"Страница загружалась слишком долго: {load_time:.2f} секунд"

    # Дополнительный пример параметризованного теста для проверки нескольких пользователей
    @pytest.mark.parametrize("username, password, expected_result", [
        ("standard_user", "secret_sauce", "success"),
        ("problem_user", "secret_sauce", "success"),
        ("performance_glitch_user", "secret_sauce", "success"),
    ])
    @allure.title("Параметризованный тест логина для пользователя: {username}")
    def test_parametrized_login(self, browser, username, password, expected_result):
        """Пример параметризованного теста (опционально)."""
        login_page = LoginPage(browser).load()
        login_page.login(username, password)

        if expected_result == "success":
            assert "inventory" in login_page.get_current_url().lower()
        else:
            assert login_page.get_error_message() != ""