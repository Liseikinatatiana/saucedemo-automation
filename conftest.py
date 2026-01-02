import pytest
import allure
from helpers.webdriver_factory import WebDriverFactory

@pytest.fixture(scope="function")
def browser():
    """Фикструра Pytest для инициализации и закрытия браузера."""
    driver = None
    try:
        # Для локального запуска можно установить headless=False
        driver = WebDriverFactory.get_driver(browser_name="chrome", headless=True)
        driver.implicitly_wait(5)
        yield driver
    finally:
        if driver:
            driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для создания скриншотов при падении теста."""
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get('browser')
        if driver:
          allure.attach(
                driver.get_screenshot_as_png(),
                name="screenshot_on_failure",
                attachment_type=allure.attachment_type.PNG
            )