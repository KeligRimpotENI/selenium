from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By


class CheckOutPage():
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.guestCheckout = "//label[@for='input-account-guest']"
        self.fieldFirstname = "//input[@name='firstname']"
        self.fieldLastname = "//input[@name='lastname']"
        self.fieldEmail = "//input[@name='email']"
        self.fieldTelephone = "//input[@name='telephone']"
        self.fieldCompany = "//input[@name='company']"
        self.fieldAddress_1 = "//input[@name='address_1']"
        self.fieldAdress_2 = "//input[@name='address_2']"
        self.fieldCity = "//input[@name='city']"
        self.fieldPostcode = "//input[@name='postcode']"
        self.listCountry = "//*[@value='74']/text()"
        self.listRegion = "//*[@value='1143']/text()"
        self.acceptConditionsTerms = "//*[@for='input-agree']"
        self.continueButton = "//*[@id='button-save']"

    def select_guestCheckout(self):
        c_guestCheckout = self.driver.find_element(By.XPATH, self.guestCheckout)
        c_guestCheckout.click()

    def input_mandatoryFields(self, firstName, lastName, email, telephone, company, address_1, adress_2, city, postCode:str):
        c_fieldFirstname = self.driver.find_element(By.XPATH, self.fieldFirstname)
        c_fieldFirstname.click()

        c_fieldLastname = self.driver.find_element(By.XPATH, self.fieldLastname)
        c_fieldLastname.click()

        c_fieldEmail = self.driver.find_element(By.XPATH, self.fieldEmail)
        c_fieldEmail.click()

        c_fieldTelephone = self.driver.find_element(By.XPATH, self.fieldTelephone)
        c_fieldTelephone.click()

        c_fieldCompany = self.driver.find_element(By.XPATH, self.fieldCompany)
        c_fieldCompany.click()

        c_fieldAddress_1 = self.driver.find_element(By.XPATH, self.fieldAddress_1)
        c_fieldAddress_1.click()  

        c_fieldAdress_2 = self.driver.find_element(By.XPATH, self.fieldAdress_2)
        c_fieldAdress_2.click()

        c_fieldCity = self.driver.find_element(By.XPATH, self.fieldCity)
        c_fieldCity.click()  

        c_fieldPostcode = self.driver.find_element(By.XPATH, self.fieldPostcode)
        c_fieldPostcode.click()

    def click_listCountry(self):
        c_listCountry = self.driver.find_element(By.XPATH, self.listCountry)
        c_listCountry.click()
    
    def click_listRegion(self):
        c_listRegion = self.driver.find_element(By.XPATH, self.listRegion)
        c_listRegion.click()

    def click_acceptConditionsTerms(self):
        c_acceptConditionsTerms = self.driver.find_element(By.XPATH, self.acceptConditionsTerms)
        c_acceptConditionsTerms.click()
    
    def click_continueButton(self):
        c_continueButton = self.driver.find_element(By.XPATH, self.continueButton)
        c_continueButton.click()