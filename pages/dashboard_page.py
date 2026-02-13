"""
Dashboard page object.
Verifies successful login by checking the Dashboard heading.
"""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class DashboardPage(BasePage):
    """Page Object for the Dashboard page (post-login)."""

    def __init__(self, driver):
        super().__init__(driver)

    # Locators (from recorded actions - wait for Dashboard heading)
    DASHBOARD_HEADING = (By.XPATH, "//h1[normalize-space()='Dashboard']")
    # Logout flow locators (from Dashboard CSV)
    USER_MENU = (By.XPATH, "//span[@class='hidden lg:inline font-semibold']")  # Demo User
    LOGOUT_BUTTON = (By.XPATH, "//span[@class='font-medium'][normalize-space()='Logout']")
    LOGOUT_SUCCESS_MESSAGE = (
        By.XPATH,
        "//p[contains(., 'logged out successfully')]",
    )

    def is_displayed(self, timeout: int = None) -> bool:
        """
        Verify that the Dashboard page is displayed after successful login.

        Returns:
            True if Dashboard heading is visible, False otherwise.
        """
        return self.is_element_visible(self.DASHBOARD_HEADING, timeout)

    def get_heading_text(self) -> str:
        """Get the Dashboard heading text."""
        return self.get_text(self.DASHBOARD_HEADING)

    def hover_user_menu(self) -> None:
        """Mouse over user menu (Demo User) to reveal dropdown."""
        self.hover(self.USER_MENU)

    def click_logout(self) -> None:
        """Click the Logout option in the user dropdown."""
        self.click(self.LOGOUT_BUTTON)

    def logout(self) -> None:
        """Perform logout: hover user menu and click Logout."""
        self.hover_user_menu()
        self.click_logout()

    def is_logout_success_visible(self, timeout: int = None) -> bool:
        """Check if logout success message is displayed."""
        return self.is_element_visible(self.LOGOUT_SUCCESS_MESSAGE, timeout)
