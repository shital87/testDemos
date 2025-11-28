import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
driver.maximize_window()
driver.find_element(By.XPATH,"//input[@id='autosuggest']").send_keys("Ind")
time.sleep(1)
contries=driver.find_elements(By.XPATH,"//li[@class='ui-menu-item']")

#//ul[@id='ui-id-1']-> this is the parent it has all the child but dont use this as its not clickable you have to find the locator which is clickable

for i in contries:
    if i.text == "India":
        i.click()
        break
assert "British Indian Ocean Territory" in (contries[0].get_attribute("innerHTML"))
assert (driver.find_element(By.XPATH,"//input[@id='autosuggest']").get_attribute("value")) == "India"





