import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.Product_page import ProductPage
from pages.base_page import BasePage

class SearchResultPage(BasePage):
    FIRST_PRODUCT = (By.XPATH,"//div[text()='adidas adizero Evo SL Woven']")

    def __init__(self,driver):
        super().__init__(driver)

    def click_first_product(self):
        self.wait.until(EC.visibility_of_element_located(self.FIRST_PRODUCT))
        # self.driver.execute_script("arguments[0].click();",self.driver.find_element(By.XPATH,"//div[text()='adidas adizero Evo SL Woven']"))
        # time.sleep(2)
        self.click(self.FIRST_PRODUCT)
