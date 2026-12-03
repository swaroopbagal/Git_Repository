import pytest

BASE_URL = "https://www.saucedemo.com/"


@pytest.fixture(autouse=True)
def open_application(page):
    """Start every test on the SauceDemo login page."""
    page.goto(BASE_URL, wait_until="domcontentloaded")
