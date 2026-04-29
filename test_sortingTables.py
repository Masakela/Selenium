from selenium import webdriver
from selenium.webdriver.common.by import By


def test_sort(browserInstance):
    driver = browserInstance
    sortedVeggiesList = []
    driver = webdriver.Chrome()
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    driver.maximize_window()

    driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()
    veggieWebElements = driver.find_elements(By.XPATH, "//tr/td[1]")

    for veggieWebElement in veggieWebElements:
        sortedVeggiesList.append(veggieWebElement.text)

    originalList = sortedVeggiesList.copy()
    sortedVeggiesList.sort()
    assert sortedVeggiesList == originalList