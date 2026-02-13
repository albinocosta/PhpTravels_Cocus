"""
Login page object.
Locators and actions for the PHP Travels login page.
"""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.config import LOGIN_URL


class LoginPage(BasePage):
    """Page Object for the Login page."""

    def __init__(self, driver, url: str = LOGIN_URL):
        super().__init__(driver, url)

    # Locators (from recorded actions)
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    SIGN_IN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    # Error message locators (valid email + invalid password scenario)
    ERROR_INVALID_CREDENTIALS = (By.XPATH, "//p[normalize-space()='Error Invalid Credentials']")
    # Second p in same div as error message (CSV: p:nth-child(2))
    ATTEMPTS_REMAINING = (
        By.XPATH,
        "//div[.//p[normalize-space()='Error Invalid Credentials']]/p[2]",
    )

    def enter_email(self, email: str) -> None:
        """Enter email in the Email Address field."""
        self.type_text(self.EMAIL_INPUT, email)

    def enter_password(self, password: str) -> None:
        """Enter password in the Password field."""
        self.type_text(self.PASSWORD_INPUT, password)

    def click_sign_in(self) -> None:
        """Click the Sign In button."""
        self.click(self.SIGN_IN_BUTTON)

    def login(self, email: str, password: str) -> None:
        """
        Perform full login flow: enter credentials and submit.
        Convenience method that chains common actions.
        """
        self.navigate()
        self.enter_email(email)
        self.enter_password(password)
        self.click_sign_in()

    def is_invalid_credentials_error_visible(self, timeout: int = None) -> bool:
        """Check if 'Error Invalid Credentials' message is displayed."""
        return self.is_element_visible(self.ERROR_INVALID_CREDENTIALS, timeout)

    def get_attempts_remaining_text(self, timeout: int = None) -> str:
        """Get the 'X attempts remaining' text (e.g. '4 attempts remaining')."""
        return self.get_text(self.ATTEMPTS_REMAINING, timeout)
