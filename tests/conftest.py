"""
Pytest fixtures for test configuration.
Provides WebDriver instance and page objects to tests.
"""

import pytest

from utils.driver import create_driver
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.flights_page import FlightsPage
from utils.config import TEST_EMAIL, TEST_PASSWORD


@pytest.fixture(scope="function")
def driver():
    """
    Create a new WebDriver instance for each test.
    Ensures tests run in isolation.
    """
    browser = create_driver(headless=False)
    yield browser
    browser.quit()


@pytest.fixture
def login_page(driver):
    """Login page object with driver injected."""
    return LoginPage(driver)


@pytest.fixture
def dashboard_page(driver):
    """Dashboard page object with driver injected."""
    return DashboardPage(driver)


@pytest.fixture
def flights_page(driver):
    """Flights page object with driver injected."""
    return FlightsPage(driver)


@pytest.fixture
def logged_in_flights_page(login_page, dashboard_page, flights_page):
    """
    Setup fixture for flight tests requiring a logged-in user.
    Performs login, verifies Dashboard, then navigates to Flights page.
    """
    login_page.login(email=TEST_EMAIL, password=TEST_PASSWORD)
    assert dashboard_page.is_displayed(), "Login setup failed: Dashboard not displayed"
    flights_page.navigate()
    return flights_page


@pytest.fixture
def logged_in_dashboard(login_page, dashboard_page):
    """
    Setup fixture for tests requiring a logged-in user (e.g. logout).
    Performs login first, then yields dashboard page.
    """
    login_page.login(email=TEST_EMAIL, password=TEST_PASSWORD)
    assert dashboard_page.is_displayed(), "Login setup failed: Dashboard not displayed"
    return dashboard_page


@pytest.fixture
def login_page_unblock_teardown(login_page):
    """
    Login page for invalid-password tests, with teardown to reset account.
    After test, performs successful login to clear failed attempts counter
    and avoid account lockout on subsequent runs.
    """
    yield login_page
    # Teardown: successful login resets the failed attempts counter
    login_page.login(email=TEST_EMAIL, password=TEST_PASSWORD)
