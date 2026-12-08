from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    # == PAGE OBJECTS ==
    CART_ITEMS = (By.CSS_SELECTOR, ".cart_item")
    CART_ITEM_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    CART_ITEM_DESC = (By.CSS_SELECTOR, ".inventory_item_desc")
    CART_ITEM_PRICE = (By.CSS_SELECTOR, ".inventory_item_price")
    CART_PAGE_TITLE = (By.CSS_SELECTOR, ".title")

    REMOVE_BUTTON = (By.CSS_SELECTOR, ".cart_button")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    # == PAGE ACTIONS ==
    def is_loaded(self):
        return self.has_text(self.CART_PAGE_TITLE, "Your Cart")

    def get_cart_items_count(self):
        items = self.find_elements(self.CART_ITEMS)
        return len(items)

    def get_first_cart_item_data(self):
        items = self.find_elements(self.CART_ITEMS)
        first_item = items[0]

        return {
            "name": first_item.find_element(*self.CART_ITEM_NAME).text,
            "description": first_item.find_element(*self.CART_ITEM_DESC).text,
            "price": first_item.find_element(*self.CART_ITEM_PRICE).text,
        }

    def remove_first_cart_item(self):
        items = self.find_elements(self.CART_ITEMS)
        first_item = items[0]
        first_item.find_element(*self.REMOVE_BUTTON).click()

    def is_cart_badge_displayed(self):
        return self.is_element_present(self.CART_BADGE)

    def get_cart_item_names(self):
        name_elements = self.find_elements(self.CART_ITEM_NAMES)
        return [element.text for element in name_elements]

    def click_checkout (self):
        self.click (self.CHECKOUT_BUTTON)