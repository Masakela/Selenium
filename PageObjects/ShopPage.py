from selenium.webdriver.common.by import By

from SeleniumTest.PageObjects.Checkout_ConfirmationPage import Checkout_Confirmation
from SeleniumTest.utils.browserUtils import BrowserUtils


class ShopPage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.top_nav_shop_link = (By.CSS_SELECTOR, " a[href*='shop']")
        self.product_cards = (By.XPATH, "//div[@class='card h-100']")
        self.cart_button = (By.CSS_SELECTOR, "a[class*='btn-primary']")

    def add_product_to_cart(self, product_name):
        self.driver.find_element(*self.top_nav_shop_link).click()
        products = self.driver.find_elements(*self.product_cards)

        for product in products:
            productName = product.find_element(By.XPATH, "div/h4/a").text
            if productName == product_name:
                product.find_element(By.XPATH, "div/button").click()

    def go_to_cart(self):
        self.driver.find_element(*self.cart_button).click()
        # checkout_confirmation = Checkout_Confirmation(self.driver)
        # return checkout_confirmation

