from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:

    def __init__(self,driver):
        self.driver=driver


    def type_into_element(self,text,locator_name,locator_value):                                             #Creating a reusable method for typing to optimize the code
        element = self.get_element(locator_name,locator_value)
        element.click()                                                                                      #Below 3 steps we need to execute when typing something in a field
        element.clear()
        element.send_keys(text)

    def element_click(self,locator_name,locator_value):
        element = self.get_element(locator_name,locator_value)
        element.click()

    def check_display_status_of_element(self,locator_name,locator_value):                      #This method will be used to check the status of the element
        element = self.get_element(locator_name,locator_value)
        return element.is_displayed()

    def retrieve_element_text(self,locator_name,locator_value):                                #This method used to retrieve the text of the element
        element = self.get_element(locator_name,locator_value)
        return element.text

    def get_element(self,locator_name,locator_value):
        wait=WebDriverWait(self.driver,60)
        element=None
        if locator_name.endswith("_id"):
            element = self.driver.find_element(By.ID, locator_value)                                                              #self.driver.find_element(By.ID, locator_value)
        elif locator_name.endswith("_name"):
            element = self.driver.find_element(By.NAME, locator_value)
        elif locator_name.endswith("_class_name"):
            element = self.driver.find_element(By.CLASS_NAME, locator_value)
        elif locator_name.endswith("_link_text"):
            element = self.driver.find_element(By.LINK_TEXT, locator_value)
        elif locator_name.endswith("_xpath"):
            element = self.driver.find_element(By.XPATH, locator_value)
        elif locator_name.endswith("_css"):
            element = self.driver.find_element(By.CSS_SELECTOR, locator_value)

        return element
