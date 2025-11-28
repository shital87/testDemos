from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from Utils.BrowserUtils import BrowserMethod


class SuccessPage(BrowserMethod):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.checkoutBtn=(By.XPATH, "//button[@class='btn btn-success']")
        self.searchEle=(By.ID, "country")
        self.countryLink=(By.LINK_TEXT, "India")
        self.checkbox=(By.XPATH, "//label[@for='checkbox2']")
        self.submitBtn=(By.XPATH, "//input[@type='submit']")
        self.successMsg=(By.XPATH, "//div[@class='alert alert-success alert-dismissible']")

    def scroll_into_view(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def clickOnCheckoutBtn(self):
        # self.driver.find_element(*self.checkoutBtn).click()
        ele = self.driver.find_element(*self.checkoutBtn)
        self.scroll_into_view(ele)
        ele.click()

    def searchandSelectContry(self,country):
        self.driver.find_element(*self.searchEle).send_keys(country)
        WebDriverWait(self.driver, 10).until(expected_conditions.presence_of_element_located((By.LINK_TEXT, "India"))).click()

    def clickCheckboxnSubmitBtn(self):
        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element(*self.submitBtn).click()

    def verifySuccessMsg(self):
        msg = self.driver.find_element(*self.successMsg).text
        return msg


