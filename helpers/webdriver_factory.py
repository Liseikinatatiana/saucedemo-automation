from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

class WebDriverFactory:
    """Фабрика для создания и настройки экземпляра WebDriver."""

    @staticmethod
    def get_driver(browser_name="chrome", headless=False):
        if browser_name.lower() == "chrome":
            chrome_options = Options()
            if headless:
                chrome_options.add_argument("--headless=new")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--window-size=1920,1080")

            #chromedriver_path = os.path.join(os.path.dirname(__file__), '..', 'chromedriver.exe')
            service = Service(r'C:\Users\89168\OneDrive\Рабочий стол\saucedemo-automation\chromedriver.exe')
            #service = Service(ChromeDriverManager(driver_version="143.0.7499.170").install())
            driver = webdriver.Chrome(service=service, options=chrome_options)
            return driver
        else:
            raise ValueError(f"Browser '{browser_name}' is not supported")