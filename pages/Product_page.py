import time

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductPage(BasePage):
    SELECT_SIZE = (By.XPATH,"//label[text()='8.0']")
    ADD_TO_CART = (By.XPATH,"//button[text()='Add To Cart']")
    WISHLIST = (By.XPATH,'//a[@title="Add To Wish List"]')
    ADD_TO_WISHLIST_POPUP = (By.XPATH,"//button[text()='Add to List']")
    VIEW_WISHLIST = (By.LINK_TEXT,'View Lists')

    def __init__(self,driver):
        super().__init__(driver)


    def add_to_wishlist(self):
        # time.sleep(4)
        self.click(self.SELECT_SIZE)
        # time.sleep(2)
        self.click(self.WISHLIST)
        # time.sleep(2)
        self.click(self.ADD_TO_WISHLIST_POPUP)
        # time.sleep(2)
        self.click(self.VIEW_WISHLIST)
        # time.sleep(2)
