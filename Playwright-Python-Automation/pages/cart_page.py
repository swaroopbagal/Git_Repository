class CartPage:
    def __init__(self, page):
        self.page = page
        self.cart_item = page.locator('[data-test="inventory-item"]')
        self.remove_button = page.locator('[data-test="remove-sauce-labs-backpack"]')

    def item_count(self):
        return self.cart_item.count()

    def remove_backpack(self):
        self.remove_button.click()
