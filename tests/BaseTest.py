from datetime import datetime
import pytest

@pytest.mark.usefixtures("setup_and_teardown","log_on_failure")                          #We need to use this usefixture decorator before the class so that it can use the fixture from conftest.py file
class BaseTest:

    # Creating a reusable method to generate invalid email address with timestamp & will call this to generate invalid mail
    # It is not a test & pytest will not recognize it as it does not start with test keyword
    def generate_email_with_timestamp(self):                                                     #It can be accessed in test_login & test_register as both of them are child class of BaseTest
        timestamp = datetime.now().strftime("%Y_%m_%d_%H_%M_%S")
        return "rajsri" + timestamp + "@gmail.com"