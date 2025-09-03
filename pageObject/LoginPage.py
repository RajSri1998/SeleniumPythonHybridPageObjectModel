from selenium.webdriver.support.wait import WebDriverWait
from pageObject.AccountPage import AccountPage
from pageObject.BasePage import BasePage


class LoginPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)                                                             #this constructor will invoke the constructor in the parent class (BasePage) & it is passing the driver to the parent class

    email_add_field_id="input-email"
    password_field_id="input-password"
    login_button_xpath="//input[@value='Login']"
    warning_message_xpath='//div[@id="account-login"]/div[1]'



    def enter_email_add(self,email_address_text):
        self.type_into_element(email_address_text,"email_add_field_id",self.email_add_field_id)

    def enter_password(self,password_text):
        self.type_into_element(password_text,"password_field_id",self.password_field_id)

    def click_on_login_button(self):
        self.element_click("login_button_xpath",self.login_button_xpath)
        return AccountPage(self.driver)

    def login_to_application(self,email_address_text,password_text):
        self.enter_email_add(email_address_text)
        self.enter_password(password_text)
        return self.click_on_login_button()          #As this method wil  return object of Account page so returning it again from this method frp, where called



    def retrieve_warning_message(self):
        wait = WebDriverWait(self.driver, 60)
        return self.retrieve_element_text("warning_message_xpath",self.warning_message_xpath)


