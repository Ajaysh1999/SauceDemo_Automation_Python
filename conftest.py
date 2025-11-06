import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(scope="function")
def setup(request):
    """Setup Chrome browser for all tests."""
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    # Disable password manager & credentials prompts
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.default_content_setting_values.notifications": 2
    }
    chrome_options.add_experimental_option("prefs", prefs)

    # Also suppress 'Chrome is being controlled by automated software'
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
    chrome_options.add_experimental_option('useAutomationExtension', False)

    # Ensure correct Chrome binary path
    chrome_options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

    driver_path = ChromeDriverManager().install()
    if not driver_path.endswith(".exe"):
        driver_dir = os.path.dirname(driver_path)
        for file in os.listdir(driver_dir):
            if file.startswith("chromedriver") and file.endswith(".exe"):
                driver_path = os.path.join(driver_dir, file)
                break

    service = Service(driver_path)
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.get("https://www.saucedemo.com/")
    request.cls.driver = driver
    yield
    driver.quit()
