"""
Flights page tests.
Requires setup: user must be logged in before flight search.
"""

import pytest

from utils.config import (
    DEPARTURE_CITY_CODE,
    DEPARTURE_CITY_NAME,
    ARRIVAL_CITY_CODE,
    ARRIVAL_CITY_NAME,
)


class TestFlightSearchNoResults:
    """
    Test flight search that returns no available flights.
    Setup: login, then navigate to flights page.
    """

    @pytest.mark.order(20)
    def test_search_by_date_returns_no_flights_found(
        self, logged_in_flights_page
    ):
        """
        Verify flight search with LIS-PAR and date selection
        returns 'No flights found' message.
        """
        flights_page = logged_in_flights_page

        # Steps 2-3: Departure - enter LIS, select Lisbon, Portugal
        flights_page.select_departure_city(
            city_code=DEPARTURE_CITY_CODE,
            city_suggestion=DEPARTURE_CITY_NAME,
        )

        # Steps 4-5: Arrival - enter PAR, select Paris, France
        flights_page.select_arrival_city(
            city_code=ARRIVAL_CITY_CODE,
            city_suggestion=ARRIVAL_CITY_NAME,
        )

        # Select date in calendar (before search)
        flights_page.select_first_available_date()

        # Step 6: Click Search Flights
        flights_page.click_search_flights()

        # Step 7: Verify 'No flights found'
        assert flights_page.is_no_flights_found_visible(), (
            "Expected 'No flights found' message for search with no results"
        )
