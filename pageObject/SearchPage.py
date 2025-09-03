from selenium.webdriver.common.by import By

from pageObject.BasePage import BasePage


class SearchPage(BasePage):

    def __init__(self,driver):
        super().__init__(driver)                                                           #this constructor will invoke the constructor in the parent class (BasePage) & it is passing the driver to the parent class

    valid_hp_product_link_text="HP LP3065"
    no_product_message_xpath="//input[@id='button-search']/following-sibling::p"     #Used in test_search tests

    def display_status_of_valid_product(self):
        return self.check_display_status_of_element("valid_hp_product_link_text",self.valid_hp_product_link_text)

    def retrieve_no_product_message(self):
        return self.retrieve_element_text("no_product_message_xpath",self.no_product_message_xpath)