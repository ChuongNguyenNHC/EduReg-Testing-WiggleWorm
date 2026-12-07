"""Page Object Model for the Swag Labs login & session navigation (R01)."""

from playwright.sync_api import Locator, Page


class LoginPage:
    """Encapsulates Swag Labs login form, error banner, and sidebar logout actions."""

    URL = "https://www.saucedemo.com/"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.username_input: Locator = page.locator('[data-test="username"]')
        self.password_input: Locator = page.locator('[data-test="password"]')
        self.login_button: Locator = page.locator('[data-test="login-button"]')
        self.error_banner: Locator = page.locator('[data-test="error"]')
        self.error_close_button: Locator = page.locator('[data-test="error-button"]')
        self.menu_button: Locator = page.locator("#react-burger-menu-btn")
        self.logout_link: Locator = page.locator("#logout_sidebar_link")

    def open(self) -> None:
        """Navigate to the Swag Labs login page."""
        self.page.goto(self.URL)

    def login(self, username: str, password: str) -> None:
        """Fill credentials and submit the login form."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def logout(self) -> None:
        """Open the sidebar menu and click Logout."""
        self.menu_button.click()
        self.logout_link.click()

    def dismiss_error(self) -> None:
        """Click the close (X) icon on the login error banner."""
        self.error_close_button.click()
