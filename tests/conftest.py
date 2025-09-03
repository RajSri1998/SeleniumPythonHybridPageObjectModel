import allure
import pytest
from allure_commons.types import AttachmentType
from selenium import webdriver

from Utilities import ReadConfigurations

@pytest.fixture()
def log_on_failure(request):
    yield
    item = request.node
    if item.rep_call.failed:
        allure.attach(driver.get_screenshot_as_png(), name="failed_test_ss",attachment_type=AttachmentType.PNG)                        #this line will capture ss in allure report


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
    return rep


#We are basically creating fixtures at centralized location so as to reduce the redundancy in mutiple python files & all the python test files can access this fixture

driver=None  #Global declaration of driver

@pytest.fixture()
def setup_and_teardown(request):                                                          #This setup code need to run before every test method
    browser=ReadConfigurations.read_configuration("basic info","browser")   #Will return the value of the browser
    global driver                                                                         #Using the global variable here
    if browser.__eq__("chrome"):
        driver=webdriver.Chrome()
    elif browser.__eq__("firefox"):
        driver=webdriver.Firefox()
    elif browser.__eq__("edge"):
        driver=webdriver.Edge()
    else:
        print("Enter a valid browser name from this list chrome/firefox/edge")
    driver.maximize_window()
    app_url=ReadConfigurations.read_configuration("basic info","url")
    driver.get(app_url)                      #We have also removed the hardcoding of url as well from the conftest.py file as it is reading from config.ini creating easy maintenance
    request.cls.driver=driver                #We are creating request fixture here where cls stands for class, it will make driver the pat of the class, now the driver is at class level, so to access driver in other python files , we need to use self keyword
    yield
    driver.quit()                      #This teardown code need to run after every test method execution