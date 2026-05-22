import os
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


@pytest.fixture
def browser(playwright_instance):
    browser = playwright_instance.chromium.launch(headless=True)
    yield browser
    browser.close()


@pytest.fixture
def page(browser, request):
    context = browser.new_context()
    page = context.new_page()
    # attach page to the test item so hooks can access it
    request.node.page = page
    yield page
    context.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()
    # only handle the actual test call stage
    if rep.when == "call" and rep.failed:
        page = getattr(item, "page", None)
        if page:
            screenshots_dir = os.path.join(os.getcwd(), "report", "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)
            # create a filename safe test name
            name = item.name.replace("::", "_").replace("/", "_")
            path = os.path.join(screenshots_dir, f"{name}.png")
            try:
                page.screenshot(path=path, full_page=True)
            except Exception:
                # best effort; don't raise from hook
                pass

