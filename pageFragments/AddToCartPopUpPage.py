from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By


class AddToCartPopUpPage():
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.viewCartButton = '//*[contains(text(),"View Cart")]'

    def click_viewCartButton(self):
        c_viewCartButton = self.driver.find_element(By.XPATH, self.viewCartButton)
        c_viewCartButton.click()