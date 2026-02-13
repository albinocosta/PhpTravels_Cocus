"""
Flights page object.
Locators and actions for flight search and booking flow.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from utils.config import BASE_URL, FLIGHTS_PATH


class FlightsPage(BasePage):
    """Page Object for the Flights page."""

    def __init__(self, driver, url: str = None):
        url = url or f"{BASE_URL}{FLIGHTS_PATH}"
        super().__init__(driver, url)

    # Locators (from CSV - flight search form)
    DEPARTURE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Departure City or Airport']")
    ARRIVAL_INPUT = (By.ID, "arrival_airport_input")
    SEARCH_BUTTON = (By.XPATH, "//span[normalize-space()='Search Flights']")
    NO_FLIGHTS_HEADING = (By.XPATH, "//h3[normalize-space()='No flights found']")

    # Calendar selectors (for date picker)
    CALENDAR_TABLE = (By.CSS_SELECTOR, "table.w-full.border-collapse")
    CALENDAR_ACTIVE_DAY = (By.CSS_SELECTOR, "tbody .day.active")

    SUGGESTION_CARD = (By.CSS_SELECTOR, "div.cursor-pointer.border-b")

    def _select_city_suggestion(self, city_suggestion: str) -> None:
        """Click on first city suggestion from dropdown (cursor-pointer card)."""
        # Wait for dropdown to load and first card to be visible
        self.wait.until(EC.visibility_of_element_located(self.SUGGESTION_CARD))
        elements = self.driver.find_elements(*self.SUGGESTION_CARD)
        elements[0].click()

    def select_departure_city(self, city_code: str, city_suggestion: str) -> None:
        """
        Type airport code and select the matching city from dropdown.

        Args:
            city_code: IATA code to type (e.g. 'LIS').
            city_suggestion: Full text of suggestion to click (e.g. 'Lisbon, Portugal').
        """
        self.type_text(self.DEPARTURE_INPUT, city_code)
        self._select_city_suggestion(city_suggestion)

    def select_arrival_city(self, city_code: str, city_suggestion: str) -> None:
        """
        Type airport code and select the matching city from dropdown.

        Args:
            city_code: IATA code to type (e.g. 'PAR').
            city_suggestion: Full text of suggestion to click (e.g. 'Paris, France').
        """
        self.type_text(self.ARRIVAL_INPUT, city_code)
        self._select_city_suggestion(city_suggestion)

    def select_first_available_date(self) -> None:
        """
        Select the first available (active) date in the calendar.
        Uses date picker table structure. Uses JS click if element not interactable.
        """
        tables = self.driver.find_elements(*self.CALENDAR_TABLE)
        if not tables:
            raise AssertionError("Calendar table not found")
        table = tables[0]
        elements = table.find_elements(*self.CALENDAR_ACTIVE_DAY)
        if not elements:
            raise AssertionError("No active day found in calendar")
        day_element = elements[0]
        # Scroll into view, wait for visibility, then JS click (calendar may be overlapped)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", day_element)
        self.wait.until(EC.visibility_of(day_element))
        self.driver.execute_script("arguments[0].click();", day_element)

    def click_search_flights(self) -> None:
        """Click the Search Flights button."""
        self.click(self.SEARCH_BUTTON)

    def is_no_flights_found_visible(self, timeout: int = None) -> bool:
        """Check if 'No flights found' message is displayed."""
        return self.is_element_visible(self.NO_FLIGHTS_HEADING, timeout)
