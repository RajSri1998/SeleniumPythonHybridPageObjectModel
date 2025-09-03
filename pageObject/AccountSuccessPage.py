from selenium.webdriver.support.wait import WebDriverWait
from pageObject.BasePage import BasePage


class AccountSuccessPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)                                                         #this constructor will invoke the constructor in the parent class (BasePage) & it is passing the driver to the parent class

    account_creation_message_xpath="//div[@id='content']/h1"


    def retrieve_account_creation_message(self):
        wait=WebDriverWait(self.driver,60)
        return self.retrieve_element_text("account_creation_message_xpath",self.account_creation_message_xpath)
