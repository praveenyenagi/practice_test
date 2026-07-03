import time

from pages.Product_page import ProductPage
from tests.base_test import BaseTest
from pages.search_results_page import SearchResultPage
from pages.homepage_warehouse import HomePage

class TestAddToWishlist(BaseTest):

    def test_wishlist(self):

        home_page = HomePage(self.driver)
        search_result_page = SearchResultPage(self.driver)
        product_page= ProductPage(self.driver)

        #Handle cookies to avert ElementClickInterceptedException
        home_page.accept_cookies()
        home_page.search_product('Running Shoes')
        search_result_page.click_first_product()
        product_page.add_to_wishlist()






