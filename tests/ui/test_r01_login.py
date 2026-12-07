"""Automated UI tests for R01 – Đăng nhập & Đăng xuất on Swag Labs (Nguyễn Minh Đại)."""

import pytest
from playwright.sync_api import Page, expect

from tests.ui.pages.login_page import LoginPage


@pytest.mark.parametrize(
    ("case_id", "username", "password", "expected_url_part", "expected_error"),
    [
        ("TC-R01-08", "", "secret_sauce", None, "Epic sadface: Username is required"),
        ("TC-R01-09", "standard_user", "", None, "Epic sadface: Password is required"),
        (
            "TC-R01-10",
            "standard_user",
            "wrong_pass",
            None,
            "Epic sadface: Username and password do not match any user in this service",
        ),
        (
            "TC-R01-02",
            "locked_out_user",
            "secret_sauce",
            None,
            "Epic sadface: Sorry, this user has been locked out.",
        ),
        ("TC-R01-01", "standard_user", "secret_sauce", "/inventory.html", None),
    ],
)
def test_login_decision_table(
    page: Page,
    case_id: str,
    username: str,
    password: str,
    expected_url_part: str | None,
    expected_error: str | None,
) -> None:
    """Cover Decision Table rules R1–R5 for Swag Labs login (TC-R01-01, 02, 08, 09, 10)."""
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(username, password)

    if expected_url_part:
        expect(page).to_have_url(f"https://www.saucedemo.com{expected_url_part}")
        expect(page.locator(".title")).to_have_text("Products")
    else:
        expect(page).to_have_url(LoginPage.URL)
        expect(login_page.error_banner).to_be_visible()
        expect(login_page.error_banner).to_have_text(expected_error)


def test_logout_and_direct_url_protection(page: Page) -> None:
    """Verify sidebar logout clears session and blocks direct access to /inventory.html (TC-R01-19, 20)."""
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    login_page.logout()
    expect(page).to_have_url(LoginPage.URL)

    page.goto("https://www.saucedemo.com/inventory.html")
    expect(page).to_have_url(LoginPage.URL)
    expect(login_page.error_banner).to_have_text(
        "Epic sadface: You can only access '/inventory.html' when you are logged in."
    )


def test_login_error_banner_dismiss_and_password_masking(page: Page) -> None:
    """Verify password field masks input and error banner X button dismisses alerts (TC-R01-17, 18)."""
    login_page = LoginPage(page)
    login_page.open()

    expect(login_page.password_input).to_have_attribute("type", "password")

    login_page.login("", "")
    expect(login_page.error_banner).to_be_visible()

    login_page.dismiss_error()
    expect(login_page.error_banner).to_be_hidden()
