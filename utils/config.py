"""
Test configuration and test data.
All test data is centralized here for easy maintenance and documentation.
URL pattern: BASE_URL + path (e.g. BASE_URL + FLIGHTS_PATH).
"""

# Base URL and paths
BASE_URL = "https://www.phptravels.net"
LOGIN_PATH = "/login"
FLIGHTS_PATH = "/flights"

# Full URLs
LOGIN_URL = f"{BASE_URL}{LOGIN_PATH}"
FLIGHTS_URL = f"{BASE_URL}{FLIGHTS_PATH}"

# Login credentials (from COCUS Challenge PDF)
TEST_EMAIL = "user@phptravels.com"
TEST_PASSWORD = "demouser"

# Invalid credentials for failure scenarios
INVALID_PASSWORD = "wrongpassword"
INVALID_EMAIL = "invalid@example.com"

# Flight search test data (LIS-PAR, no flights scenario)
DEPARTURE_CITY_CODE = "LIS"
DEPARTURE_CITY_NAME = "Lisbon, Portugal"
ARRIVAL_CITY_CODE = "PAR"
ARRIVAL_CITY_NAME = "Paris, France"

# Timeouts (seconds)
DEFAULT_TIMEOUT = 10
ELEMENT_WAIT_TIMEOUT = 15
