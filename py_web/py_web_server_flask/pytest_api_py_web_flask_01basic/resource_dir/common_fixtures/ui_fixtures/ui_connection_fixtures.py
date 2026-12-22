import pytest
from playwright.sync_api import sync_playwright


# Define a pytest fixture to set up Playwright and browser instance
@pytest.fixture(scope="session")
def browser(headless):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=headless)
        yield browser
        browser.close()


# Define a pytest fixture to create a new page and set cookies for the test
@pytest.fixture
def page(browser):
    context = browser.new_context()
    # context.add_cookies(
    #     [
    #         {
    #             "name": "cookie_consent",
    #             "value": "true",
    #             "path": "/",
    #         }
    #     ]
    # )
    page = context.new_page()
    yield page
    context.close()
