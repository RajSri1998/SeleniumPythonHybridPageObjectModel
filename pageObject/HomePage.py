from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from pageObject.BasePage import BasePage
from pageObject.LoginPage import LoginPage
from pageObject.RegisterPage import RegisterPage
from pageObject.SearchPage import SearchPage


#we have basically categorised, we will be keeping locators for each of the pages in diff files, like here we will be keeping all the locators of homepage which can be accessed by all the test files
##The class represents the structure and behavior of the Home Page of a website
class HomePage(BasePage):                                             # Now Homepage is a child class of BasePage class
    def __init__(self,driver):                                        #The constructor will be automatically called when you create an object of HomePage, here driver is the Selenium WebDriver instance passed during object creation.
        # self.driver=driver                                          #self.driver = driver stores the driver in the class so it can be used in other methods.
        super().__init__(driver)                                      #It is done when implementing reusable method, so now this constructor will invoke the constructor in the parent class (BasePage) & it is passing the driver to the parent class

                                                                      #It's better practice to store locators as variables, making maintenance easier if the locator value changes later.
    search_box_field_name="search"                                    #This is a class variable, storing the name attribute value of the search box field from the HTML, & to use it, a certain actionable class will be created as done below for this locator
    search_button_xpath="//span[@class='input-group-btn']/button"
    my_account_menu_xpath='//span[text()="My Account"]'
    login_option_link_text="Login"
    register_option_link_text="Register"

                                                                      #This is a method that simulates typing a product name into the search box, It takes one argument: product_name, which is the text to enter
                                                                      #self keyword is required to access class variables &  instance's WebDriver (driver)
                                                                      #self keyword is also required to allow this method to be used on a specific page object like how we are using this method in test_search file inside methods
    def enter_product_into_search_box_field(self,product_name):
        self.type_into_element(product_name,"search_box_field_name",self.search_box_field_name)            #Calling type function from BaseClass as Homepage is child class of BaseClass

    def click_on_search_button(self):
        self.element_click("search_button_xpath",self.search_button_xpath)
        return SearchPage(self.driver)                                          #After previous line searchPage will load so for code optimization returned the searchPage object here itself

    def click_on_my_account_menu(self):
        self.element_click("my_account_menu_xpath",self.my_account_menu_xpath)

    def select_login_option(self):
        self.element_click("login_option_link_text",self.login_option_link_text)
        return LoginPage(self.driver)

    def navigate_to_login_page(self):
        self.click_on_my_account_menu()
        return self.select_login_option()                                       #Here select login option will return object of login page & so we used return keyword to return that object from where the function is called

    def register_option(self):
        self.element_click("register_option_link_text",self.register_option_link_text)
        return RegisterPage(self.driver)

    def navigate_to_register_page(self):
        self.click_on_my_account_menu()
        return self.register_option()

    def search_for_a_product(self,product_name):                                # This method  will optimize the code by internally calling both the methods instead of separately
        self.enter_product_into_search_box_field(product_name)
        return self.click_on_search_button()




