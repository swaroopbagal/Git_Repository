import pytest
from playwright.sync_api import sync_playwright

BASE_URL = "https://www.saucedemo.com/"


@pytest.fixture
def page():
    """Launch a fresh Chromium browser page for each test."""
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        browser_context = browser.new_context()
        test_page = browser_context.new_page()
        test_page.goto(BASE_URL, wait_until="domcontentloaded")
        yield test_page
        browser_context.close()
        browser.close()
