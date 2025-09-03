
from datetime import datetime

import pytest
from selenium.webdriver.support.wait import WebDriverWait

from Utilities import ExcelUtils
from pageObject.AccountPage import AccountPage
from pageObject.HomePage import HomePage
from pageObject.LoginPage import LoginPage
from tests.BaseTest import BaseTest


class TestLogin(BaseTest):
    @pytest.mark.parametrize("email_address,password",ExcelUtils.get_data("ExcelFiles/Tutorialninja_demo.xlsx","Test_Login"))
    def test_login_with_valid_credentials(self,email_address,password):                               #After we have parametrized the test method for Data driven testing, this test will run for all the set of data present in the excel file. Earlier we had 11 test cases in total when we ran our script, now 2 more will be added as 2 extra sets of data is present in excel file
        homepage = HomePage(self.driver)
        login_page = homepage.navigate_to_login_page()
        account_page = login_page.login_to_application(email_address,password)
        assert account_page.display_status_of_edit_your_account_info()

    #Basiclly we want a new invalid email address each time we are running this test so instead of hard coding we will write some script to generate it
    def test_login_with_invalid_email_and_valid_password(self):
        homepage = HomePage(self.driver)
        login_page = homepage.navigate_to_login_page()
        login_page.login_to_application(self.generate_email_with_timestamp(),"test@123")
        expected_warning = "Warning: No match for E-Mail Address and/or Password."
        assert login_page.retrieve_warning_message().__contains__(expected_warning)

    def test_login_with_valid_email_and_invalid_password(self):
        wait = WebDriverWait(self.driver, 60)
        homepage = HomePage(self.driver)
        login_page = homepage.navigate_to_login_page()
        login_page.login_to_application("rajsri123@gmail.com","test@127893456")        #We dont need account page object here so we are not storing it in some reference variable
        expected_warning_msg = "Warning: No match for E-Mail Address and/or Password."
        assert login_page.retrieve_warning_message().__contains__(expected_warning_msg)

    def test_login_without_entering_credentials(self):
        wait = WebDriverWait(self.driver, 60)
        homepage = HomePage(self.driver)
        login_page = homepage.navigate_to_login_page()
        login_page.login_to_application("","")
        expected_warning_msg = "Warning: No match for E-Mail Address and/or Password."
        assert login_page.retrieve_warning_message().__contains__(expected_warning_msg)





