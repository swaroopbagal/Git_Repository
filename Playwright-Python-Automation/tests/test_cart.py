from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def login_as_standard_user(page):
    LoginPage(page).login("standard_user", "secret_sauce")


def test_add_product_and_verify_cart(page):
    login_as_standard_user(page)
    inventory = InventoryPage(page)
    inventory.add_backpack_to_cart()
    inventory.open_cart()

    cart = CartPage(page)
    assert cart.item_count() == 1
    assert page.get_by_text("Sauce Labs Backpack").is_visible()


def test_remove_product_from_cart(page):
    login_as_standard_user(page)
    inventory = InventoryPage(page)
    inventory.add_backpack_to_cart()
    inventory.open_cart()

    cart = CartPage(page)
    assert cart.item_count() == 1
    cart.remove_backpack()
    assert cart.item_count() == 0
