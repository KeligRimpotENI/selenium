import sys
import os
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from helpers.BaseTest import BaseTest
from pages.HomePage import HomePage
from pageFragments.HeaderPageFragment import HeaderPageFragment
from pageFragments.AddToCartPopUpPage import AddToCartPopUpPage
from pages.ProductListPage import ProductListPage
from pages.ProductPage import ProductPage
from pages.CartPage import CartPage
from pages.CheckOutPage import CheckOutPage
from time import sleep

class Test_FirstTest(BaseTest):

    @pytest.mark.test_MyFirstTest
    def test_MyFirstTest(self):
        print("My First Test")
        self.open_application()

        home = HomePage(self.driver)
        home.is_page_visible("Your Store")

        header = HeaderPageFragment(self.driver)
        header.select_menu()
        header.select_subMenu()

        productList = ProductListPage(self.driver)
        productList.clickOn_FilterInStock()
        sleep(2.5)
        productList.select_img_ProductItem()
        
        product = ProductPage(self.driver)
        product.clickAdd_CartButton()
        
        cartPopUp = AddToCartPopUpPage(self.driver)
        cartPopUp.click_viewCartButton()

        cart = CartPage(self.driver)
        cart.click_checkoutButton()

        checkout = CheckOutPage(self.driver)
        checkout.select_guestCheckout()
        checkout.input_mandatoryFields("firstName", "lastName", "email@gmail.com", "01 20 21 22 23", "company", "address_1", "adress_2", "city", "postCode")
        checkout.click_listCountry()
        checkout.click_listRegion()
        checkout.click_acceptConditionsTerms()
        sleep(2.5)
        checkout.click_continueButton()



