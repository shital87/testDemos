import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

service = Service("C:\\Users\\pritalc\\chromedriver\\chromedriver-win64\\chromedriver.exe")
driver = webdriver.Chrome(service=service)
driver.implicitly_wait(2)
driver.get("https://rahulshettyacademy.com/upload-download-test/")
driver.find_element(By.ID,'downloadButton').click()
FruitName="Apple"
time.sleep(6)
upload=(driver.find_element(By.XPATH,"//input[@type='file']"))
upload.send_keys("C:\\Users\\pritalc\\Downloads\\download.xlsx")
textlocated=(By.CSS_SELECTOR,".Toastify__toast-body div:nth-child(2)")
WebDriverWait(driver,10).until(expected_conditions.visibility_of_element_located(textlocated))
print(driver.find_element(*textlocated).text)
priceColNum=driver.find_element(By.XPATH,"//div[text()='Price']").get_attribute("data-column-id")
actualprice=driver.find_element(By.XPATH,"//div[text()='"+FruitName+"']/parent::div/parent::div/div[@id='cell-"+priceColNum+"-undefined']").text
print(actualprice)
time.sleep(2)

