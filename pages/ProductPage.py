from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By

class ProductPage():
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.addCartButton = '(//button[@title= "Add to Cart"])[2]'

    def clickAdd_CartButton(self):
        c_addCartButton = self.driver.find_element(By.XPATH, self.addCartButton)
        c_addCartButton.click()
