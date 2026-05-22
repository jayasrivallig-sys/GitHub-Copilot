from playwright.sync_api import Page


class LoginPage:
    URL = "https://practicetestautomation.com/practice-test-login/"

    def __init__(self, page: Page):
        self.page = page
        # common selectors on the practice test login page
        self.username = page.locator('input#username, input[name="username"]')
        self.password = page.locator('input#password, input[name="password"]')
        # Submit button may be a button or input[type=submit]
        self.submit = page.locator('button:has-text("Submit"), input[type="submit"]')

    def goto(self) -> None:
        self.page.goto(self.URL)

    def login(self, username: str, password: str) -> None:
        """Fill credentials and click Submit."""
        self.username.fill(username)
        self.password.fill(password)
        self.submit.click()

