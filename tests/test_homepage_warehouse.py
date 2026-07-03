import time

from tests.base_test import BaseTest
from pages.homepage_warehouse import HomePage


class TestHomePage(BaseTest):

    def test_search_for_running_shoes(self):

        home_page = HomePage(self.driver)

        #verify Home page
        assert 'Running Warehouse' in home_page.get_title()

        #search product
        home_page.search_product('Running shoes')

        #verify search results page
        assert 'Running Warehouse' in home_page.get_title()
        time.sleep(2)

    def test_navigate_to_mens_shoes(self):

        home_page=HomePage(self.driver)
        home_page.click_men_shoes_btn()
        time.sleep(2)