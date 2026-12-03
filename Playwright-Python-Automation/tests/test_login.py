from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_valid_login_opens_inventory(page):
    login = LoginPage(page)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(page)
    assert inventory.title.inner_text() == "Products"


def test_invalid_login_shows_error(page):
    login = LoginPage(page)
    login.login("wrong_user", "wrong_password")

    assert login.error_message.is_visible()
    assert "Username and password do not match" in login.error_message.inner_text()


def test_logout_returns_to_login(page):
    login = LoginPage(page)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(page)
    inventory.logout()

    assert page.locator('[data-test="login-button"]').is_visible()
