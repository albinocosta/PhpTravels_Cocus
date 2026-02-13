"""
Logout tests.
Requires setup: user must be logged in (on Dashboard) before logout steps.
"""

import pytest


class TestLogout:
    """
    Test logout flow from Dashboard.
    Setup: login first to reach Dashboard.
    Steps: hover user menu -> click Logout -> verify success message.
    """

    @pytest.mark.order(10)
    def test_logout_success_shows_confirmation_message(
        self, logged_in_dashboard
    ):
        """
        Verify logout shows 'You have been logged out successfully'.
        Based on recorded steps: wait Dashboard -> hover Demo User -> click Logout.
        """
        dashboard_page = logged_in_dashboard

        # Step 1: Dashboard is visible (ensured by setup fixture)
        assert dashboard_page.is_displayed(), "Setup failed: not on Dashboard"

        # Steps 2-3: Mouse over Demo User, click Logout
        dashboard_page.logout()

        # Step 4: Verify logout success message
        assert dashboard_page.is_logout_success_visible(), (
            "Expected 'You have been logged out successfully' message"
        )
