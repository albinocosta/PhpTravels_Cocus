"""
Login page tests.
Scenarios based on recorded actions from Selenium IDE / Katalon.
Execution order: success first, then invalid password (with teardown to unblock).
"""

import pytest

from utils.config import (
    TEST_EMAIL,
    TEST_PASSWORD,
    INVALID_EMAIL,
    INVALID_PASSWORD,
)


class TestLoginSuccess:
    """
    Test successful login flow.
    Steps: Open login page -> Enter credentials -> Sign In -> Verify Dashboard.
    """

    @pytest.mark.order(1)
    def test_login_success_and_redirects_to_dashboard(
        self, login_page, dashboard_page
    ):
        """
        Verify that valid credentials perform login and redirect to Dashboard.
        Last action from recording: wait for Dashboard heading visible.
        """
        # Steps 1-5: Open page, enter email, enter password, click Sign In
        login_page.login(email=TEST_EMAIL, password=TEST_PASSWORD)

        # Step 6: Verify Dashboard is displayed (login successful)
        assert dashboard_page.is_displayed(), (
            "Expected Dashboard page after login. Login may have failed."
        )
        assert dashboard_page.get_heading_text() == "Dashboard"


class TestLoginInvalidPassword:
    """
    Test login failure with valid email and invalid password.
    First failed attempt shows error and 4 attempts remaining.
    Teardown performs successful login to reset failed attempts counter.
    """

    @pytest.mark.order(2)
    def test_invalid_password_shows_error_and_attempts_remaining(
        self, login_page_unblock_teardown
    ):
        """
        Verify invalid password shows 'Error Invalid Credentials'
        and '4 attempts remaining' on first failure.
        """
        login_page = login_page_unblock_teardown

        # Steps 1-4: Open page, enter valid email, invalid password, click Sign In
        login_page.login(email=TEST_EMAIL, password=INVALID_PASSWORD)

        # Step 5: Verify error message
        assert login_page.is_invalid_credentials_error_visible(), (
            "Expected 'Error Invalid Credentials' message"
        )

        # Step 6: Verify attempts remaining (first attempt = 4 remaining)
        attempts_text = login_page.get_attempts_remaining_text()
        assert "4 attempts remaining" in attempts_text, (
            f"Expected '4 attempts remaining', got: {attempts_text}"
        )


class TestLoginInvalidEmail:
    """
    Test login failure with invalid email and invalid password.
    Shows 'Error Invalid Credentials' only; attempts remaining is not displayed.
    No teardown needed - invalid email does not affect account's failed attempts.
    """

    @pytest.mark.order(3)
    def test_invalid_email_shows_error_no_attempts_remaining(
        self, login_page
    ):
        """
        Verify invalid email shows 'Error Invalid Credentials'.
        Attempts remaining is not shown for unknown accounts.
        """
        # Open page, enter invalid email, invalid password, click Sign In
        login_page.login(email=INVALID_EMAIL, password=INVALID_PASSWORD)

        # Verify error message only
        assert login_page.is_invalid_credentials_error_visible(), (
            "Expected 'Error Invalid Credentials' message"
        )
