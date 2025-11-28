from selenium.webdriver.common.by import By

from PageObject.shop import Shop
from Utils.BrowserUtils import BrowserMethod


class LoginPage(BrowserMethod):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver
        self.username=(By.ID, "username")
        self.password=(By.ID, "password")
        self.signInBtn=(By.ID, "signInBtn")

    def login(self,username,password):
        self.driver.find_element(*self.username).send_keys(username)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.signInBtn).click()
        shop=Shop(self.driver)
        return shop