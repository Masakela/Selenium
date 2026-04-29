import json
import time

import openpyxl
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from SeleniumTest.PageObjects.Checkout_ConfirmationPage import Checkout_Confirmation
from SeleniumTest.PageObjects.LoginPage import LoginPage

with open(".//Data/test_e2eTestFramework.json") as reader:
    test_data = json.load(reader)
    test_list = test_data["data"]

@pytest.mark.smoke
@pytest.mark.parametrize("test_list_item", test_list)
def test_e2e(browserInstance, test_list_item):
    driver = browserInstance
    loginPage = LoginPage(driver)
    print(loginPage.getTitle())
    shop_page = loginPage.login(test_list_item["userEmail"], test_list_item["userPassword"])
    shop_page.add_product_to_cart(test_list_item["productName"])
    shop_page.go_to_cart()
    checkout_confirmation = Checkout_Confirmation(driver)
    checkout_confirmation.checkout()
    checkout_confirmation.enter_delivery_address("Ind")
    checkout_confirmation.validate_order()
    #checkout_confirmation = shop_page.go_to_cart()
    #checkout_confirmation.checkout()
    # checkout_confirmation.enter_delivery_address("Ind")
    # checkout_confirmation.validate_order()

    #making this commit for git purpose
    #Another comment got for the new branch