from selenium.webdriver.common.by import By
from PageObject.FinalSuccess import SuccessPage
from Utils.BrowserUtils import BrowserMethod


class Shop(BrowserMethod):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver
        self.shoplink=(By.XPATH, "//a[text() = 'Shop']")
        self.itemCartParent=(By.XPATH, "//div[@class='card h-100']")
        self.itemChild=(By.XPATH, "./div/h4")
        self.btnAddChild=(By.XPATH, "./div/button")
        self.goToCart=(By.XPATH, "//a[@class='nav-link btn btn-primary']")

    def clickShopLink(self):
        self.driver.find_element(*self.shoplink).click()
    def add_to_cart(self,productname):
        parent = self.driver.find_elements(*self.itemCartParent)
        for child in parent:
            nameofmobile = child.find_element(*self.itemChild).text
            print(nameofmobile)
            if nameofmobile == productname:
                child.find_element(*self.btnAddChild).click()
    def go_to_cart(self):
        self.driver.find_element(*self.goToCart).click()
        success=SuccessPage(self.driver)
        return success
