from selenium.common import TimeoutException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.search_results_page import SearchResultPage


class HomePage(BasePage):

    # ==========Locators====================#

    SEARCH_BAR = (By.ID,'searchtext')
    SEARCH_BUTTON = (By.XPATH,"//span[text()='Search']")
    MEN_SHOES_BUTTON = (By.ID,'menu_menshoe')

    COOKIE_ACCEPT = (By.XPATH, "//button[text()='Accept All Cookies']")
    COOKIE_BANNER = (By.ID, "onetrust-banner-sdk")

    #==============Constructor==================#

    def __init__(self,driver):
        super().__init__(driver)

    def search_product(self,product_name):
        self.send_keys(self.SEARCH_BAR,product_name)
        self.click(self.SEARCH_BUTTON)


    def click_men_shoes_btn(self):
        self.click(self.MEN_SHOES_BUTTON)

    # to handle  cookies
    def accept_cookies(self):
        try:
            if self.is_visible(self.COOKIE_ACCEPT,timeout=5):
                self.click(self.COOKIE_ACCEPT)
                self.logger.info("Cookie banner accepted.")

        except TimeoutException:
            self.logger.info("Cookie banner not displayed")