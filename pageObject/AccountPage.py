from selenium.webdriver.common.by import By

from pageObject.BasePage import BasePage


class AccountPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)                                                      #this constructor will invoke the constructor in the parent class (BasePage) & it is passing the driver to the parent class


    edit_your_account_info_option_link_text="Edit your account information"


    def display_status_of_edit_your_account_info(self):
        return self.check_display_status_of_element("edit_your_account_info_option_link_text",self.edit_your_account_info_option_link_text)