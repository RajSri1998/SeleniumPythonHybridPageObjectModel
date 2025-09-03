from pageObject.HomePage import HomePage
from tests.BaseTest import BaseTest


class TestSearch(BaseTest):                                                     #Inheritance, BaseTest is parent class where we have used the usefixture decorator
    #This test now has POM structure
    def test_search_for_a_valid_product(self):                                 #If a test method is a part of the class, the first parameter should be self
        home_page=HomePage(self.driver)                                        #Selenium WebDriver instance passed during object creation
        search_page=home_page.search_for_a_product("HP")
        assert search_page.display_status_of_valid_product()                   #locator present at centralized location in SearchPage class in SearchPage file

    def test_search_for_an_invalid_product(self):
        home_page = HomePage(self.driver)
        search_page=home_page.search_for_a_product("Honda")
        expected_text="There is no product that matches the search criteria."
        assert search_page.retrieve_no_product_message().__eq__(expected_text)

    def test_search_without_entering_product(self):
        home_page = HomePage(self.driver)
        search_page = home_page.search_for_a_product("Honda")
        expected_text = "There is no product that matches the search criteria."              #Have intentionally added ABC text to fail this case & capture ss in allure report
        assert search_page.retrieve_no_product_message().__eq__(expected_text)

