import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

checkboxes=driver.find_elements(By.XPATH,"//input[@type='checkbox']")
for checkbox in checkboxes:
    if(checkbox.get_attribute("value")) == "option1":
        checkbox.click()
        assert checkbox.is_selected()
radiobuttons=driver.find_elements(By.XPATH,"//input[@type='radio']")
for radiobutton in radiobuttons:
    if(radiobutton.get_attribute("value") == "radio2"):
        radiobutton.click()
        assert radiobutton.is_selected()

assert driver.find_element(By.ID,"displayed-text").is_displayed()
driver.find_element(By.ID,"hide-textbox").click()
assert not driver.find_element(By.ID,"displayed-text").is_displayed()



