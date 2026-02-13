"""
WebDriver factory and configuration.
Creates and configures Chrome WebDriver instances.
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from utils.config import DEFAULT_TIMEOUT


def create_driver(headless: bool = False) -> webdriver.Chrome:
    """
    Create and configure a Chrome WebDriver instance.

    Args:
        headless: If True, run browser in headless mode.

    Returns:
        Configured Chrome WebDriver instance.
    """
    options = Options()

    if headless:
        options.add_argument("--headless=new")

    options.add_argument("--start-maximized")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(DEFAULT_TIMEOUT)
    driver.set_page_load_timeout(30)

    return driver
