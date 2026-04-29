import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from SeleniumTest.utils.browserUtils import BrowserUtils


class Checkout_Confirmation(BrowserUtils):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.checkout_button = (By.XPATH, "//button[@class='btn btn-success']")
        self.delivery_location = (By.ID, "country")
        self.country_option = (By.LINK_TEXT, "India")
        self.terms_conditions_checkbox = (By.XPATH, "//div[@class='checkbox checkbox-primary']")
        self.purchase_button = (By.CSS_SELECTOR, "[type='submit']")
        self.success_purchase_alert_text = (By.CLASS_NAME, "alert-success")

    def checkout(self):
        self.driver.find_element(*self.checkout_button).click()

    def enter_delivery_address(self, country_name):
        self.driver.find_element(*self.delivery_location).send_keys(country_name)
        wait = WebDriverWait(self.driver, 10)
        wait.until(expected_conditions.presence_of_element_located(self.country_option))
        self.driver.find_element(*self.country_option).click()
        self.driver.find_element(*self.terms_conditions_checkbox).click()
        self.driver.find_element(*self.purchase_button).click()

    def validate_order(self):
        successText = self.driver.find_element(*self.success_purchase_alert_text).text
        assert "Success! Thank you!" in successText