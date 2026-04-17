from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By


class CartPage():
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.checkoutButton = '//*[contains(text(),"Checkout")]'

    def click_checkoutButton(self):
        c_checkoutButton = self.driver.find_element(By.XPATH, self.checkoutButton)
        c_checkoutButton.click()