from page.login_page import LoginPage
from page.logged_in_page import LoggedInPage
import pytest


def test_login_positive(page):
    """Positive test: valid credentials should navigate to the logged-in page and allow logout."""
    login = LoginPage(page)
    login.goto()
    login.login("student", "Password123")
    # wait for navigation to finish
    page.wait_for_load_state("networkidle")
    # assert the successful login URL
    assert page.url == LoggedInPage.URL

    # perform logout and assert we are back to the login form
    logged = LoggedInPage(page)
    logged.click_logout()
    # after logout, username input should be visible on the login page
    assert page.locator('input#username, input[name="username"]').is_visible()


def test_login_negative_wrong_password(page):
    """Negative test: invalid password should not navigate to logged-in page; error or login form remains."""
    login = LoginPage(page)
    login.goto()
    login.login("student", "WrongPassword")
    page.wait_for_load_state("networkidle")
    # Expect to remain on the login page (URL unchanged)
    assert page.url == LoginPage.URL
    # Expect username field visible and optionally an error message
    assert page.locator('input#username, input[name="username"]').is_visible()

