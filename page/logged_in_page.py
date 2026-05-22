from playwright.sync_api import Page


class LoggedInPage:
    URL = "https://practicetestautomation.com/logged-in-successfully/"

    def __init__(self, page: Page):
        self.page = page

    def click_logout(self) -> None:
        """Attempt to click a logout link/button using several possible texts."""
        # Try common logout link texts; use locator count checks to avoid exceptions
        if self.page.locator('text="Log out"').count() > 0:
            self.page.click('text="Log out"')
            return
        if self.page.locator('text="Log Out"').count() > 0:
            self.page.click('text="Log Out"')
            return
        if self.page.locator('text="Logout"').count() > 0:
            self.page.click('text="Logout"')
            return
        # Fallback: try to find any anchor or button that contains "log" (case-insensitive)
        anchors = self.page.locator('a, button')
        count = anchors.count()
        for i in range(count):
            text = anchors.nth(i).inner_text().lower()
            if 'log' in text:
                anchors.nth(i).click()
                return

