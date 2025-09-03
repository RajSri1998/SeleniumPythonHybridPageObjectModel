from datetime import datetime
from selenium.webdriver.support.wait import WebDriverWait

from Utilities import ExcelUtils
from pageObject.AccountSuccessPage import AccountSuccessPage
from pageObject.HomePage import HomePage
from pageObject.RegisterPage import RegisterPage
from tests.BaseTest import BaseTest


class TestRegister(BaseTest):
    def test_register_with_mandatory_fields(self):
        wait = WebDriverWait(self.driver, 60)
        homepage = HomePage(self.driver)
        register_page = homepage.navigate_to_register_page()
        account_success_page = register_page.register_an_account(
            ExcelUtils.get_cell_data("ExcelFiles/Tutorialninja_demo.xlsx","RegisterTest",2,1),               #Will read first name from sheet registertest from excel
            ExcelUtils.get_cell_data("ExcelFiles/Tutorialninja_demo.xlsx","RegisterTest",2,2),
            self.generate_email_with_timestamp(),
            ExcelUtils.get_cell_data("ExcelFiles/Tutorialninja_demo.xlsx","RegisterTest",2,3),
            "test@123","test@123","no","select")
        expected_text="Your Account Has Been Created!"
        assert account_success_page.retrieve_account_creation_message().__eq__(expected_text)

    def test_register_with_all_fields(self):
        wait = WebDriverWait(self.driver, 60)
        homepage = HomePage(self.driver)
        register_page = homepage.navigate_to_register_page()
        account_success_page = register_page.register_an_account("One", "Test", self.generate_email_with_timestamp(),"1231231231", "test@123", "test@123", "yes", "select")
        expected_text = "Your Account Has Been Created!"
        assert account_success_page.retrieve_account_creation_message().__eq__(expected_text)

    def test_register_with_duplicate_email(self):
        wait = WebDriverWait(self.driver, 60)
        homepage = HomePage(self.driver)
        register_page = homepage.navigate_to_register_page()
        register_page.register_an_account("One", "Test","raj123456@gmail.com","1231231231", "test@123", "test@123", "yes","select")
        expected_warning = "Warning: E-Mail Address is already registered!"
        assert register_page.retrieve_duplicate_email_warning().__contains__(expected_warning)

    def test_without_entering_any_fields(self):
        wait = WebDriverWait(self.driver, 60)
        homepage = HomePage(self.driver)
        register_page = homepage.navigate_to_register_page()
        register_page.register_an_account("","","","","","","no","noselect")
        assert register_page.verify_all_warnings("Warning: You must agree to the Privacy Policy!", "First Name must be between 1 and 32 characters!", "Last Name must be between 1 and 32 characters!", "E-Mail Address does not appear to be valid!", "Telephone must be between 3 and 32 characters!", "Password must be between 4 and 20 characters!")

