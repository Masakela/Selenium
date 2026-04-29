from selenium.webdriver.common.by import By

from SeleniumTest.PageObjects.ShopPage import ShopPage
from SeleniumTest.utils.browserUtils import BrowserUtils


class LoginPage(BrowserUtils):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.username_input = (By.ID, "username")
        self.password_input = (By.ID, "password")
        self.login_submit_button = (By.ID, "signInBtn")


    def login(self, username, password):
        self.driver.find_element(*self.username_input).send_keys(username) #The * argument unpacks the tuple
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.login_submit_button).click()
        shop_page = ShopPage(self.driver)
        return shop_page