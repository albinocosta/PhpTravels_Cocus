"""
Base Page Object with reusable actions for all pages.
Implements common Selenium interactions to avoid code duplication.
"""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

from utils.config import ELEMENT_WAIT_TIMEOUT


class BasePage:
    """
    Base class for all page objects.
    Provides common methods for element interaction.
    """

    def __init__(self, driver: WebDriver, url: str = None):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(driver, ELEMENT_WAIT_TIMEOUT)

    def navigate(self, url: str = None) -> None:
        """Navigate to the given URL or page URL."""
        target_url = url or self.url
        if target_url:
            self.driver.get(target_url)

    def click(self, locator: tuple, timeout: int = None) -> None:
        """
        Click on an element after waiting for it to be clickable.

        Args:
            locator: Tuple of (By strategy, value), e.g. (By.ID, "submit-btn")
            timeout: Optional custom timeout in seconds.
        """
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        element = wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def type_text(self, locator: tuple, text: str, clear_first: bool = True) -> None:
        """
        Type text into an input element.

        Args:
            locator: Tuple of (By strategy, value).
            text: Text to type.
            clear_first: If True, clears the field before typing.
        """
        element = self.wait.until(EC.visibility_of_element_located(locator))
        if clear_first:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple, timeout: int = None) -> str:
        """Get visible text from an element."""
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        element = wait.until(EC.visibility_of_element_located(locator))
        return element.text.strip()

    def get_attribute(self, locator: tuple, attribute: str) -> str:
        """Get attribute value from an element."""
        element = self.wait.until(EC.presence_of_element_located(locator))
        return element.get_attribute(attribute)

    def is_element_visible(self, locator: tuple, timeout: int = None) -> bool:
        """Check if element is visible."""
        try:
            wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout or 5)
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    def is_element_present(self, locator: tuple, timeout: int = None) -> bool:
        """Check if element is present in DOM (may not be visible)."""
        try:
            wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout or 5)
            wait.until(EC.presence_of_element_located(locator))
            return True
        except Exception:
            return False

    def wait_for_element(self, locator: tuple, timeout: int = None) -> WebElement:
        """Wait for element to be visible and return it."""
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))

    def get_element(self, locator: tuple, timeout: int = None) -> WebElement:
        """Get element (alias for wait_for_element)."""
        return self.wait_for_element(locator, timeout)

    def select_by_visible_text(self, locator: tuple, text: str) -> None:
        """Select option in dropdown by visible text."""
        from selenium.webdriver.support.ui import Select
        element = self.wait.until(EC.visibility_of_element_located(locator))
        select = Select(element)
        select.select_by_visible_text(text)

    def hover(self, locator: tuple, timeout: int = None) -> None:
        """Move mouse over element (e.g. to reveal dropdown menu)."""
        element = self.wait_for_element(locator, timeout)
        ActionChains(self.driver).move_to_element(element).perform()
