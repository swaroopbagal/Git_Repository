from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"


def wait_for(driver, locator):
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(locator)
    )


def test_valid_login_opens_inventory(driver):
    driver.get(BASE_URL)
    wait_for(driver, (By.ID, "user-name")).send_keys(USERNAME)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()

    assert wait_for(driver, (By.CLASS_NAME, "inventory_list")).is_displayed()


def test_invalid_password_shows_error(driver):
    driver.get(BASE_URL)
    wait_for(driver, (By.ID, "user-name")).send_keys(USERNAME)
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.ID, "login-button").click()

    error = wait_for(driver, (By.CSS_SELECTOR, "[data-test='error']"))
    assert "Username and password do not match" in error.text


def test_add_product_updates_cart_badge(driver):
    driver.get(BASE_URL)
    wait_for(driver, (By.ID, "user-name")).send_keys(USERNAME)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()

    wait_for(driver, (By.ID, "add-to-cart-sauce-labs-backpack")).click()
    badge = wait_for(driver, (By.CLASS_NAME, "shopping_cart_badge"))
    assert badge.text == "1"
