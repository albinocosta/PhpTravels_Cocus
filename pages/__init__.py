"""Page Object classes."""

from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.flights_page import FlightsPage

__all__ = ["BasePage", "LoginPage", "DashboardPage", "FlightsPage"]
