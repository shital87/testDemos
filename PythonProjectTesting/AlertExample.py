import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
name="Prital"
driver.find_element(By.CSS_SELECTOR,"#name").send_keys("Prital")
driver.find_element(By.CSS_SELECTOR,"#alertbtn").click()

alert =driver.switch_to.alert
assert name in alert.text
alert.accept()

time.sleep(2)