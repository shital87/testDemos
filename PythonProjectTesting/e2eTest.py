import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

serice=Service("C:\\Users\\pritalc\\chromedriver\\chromedriver-win64\\chromedriver.exe")
driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.implicitly_wait(5)
driver.find_element(By.CSS_SELECTOR,"a[href*='shop']").click()
#listOfPhone=driver.find_elements(By.XPATH,"//h4[@class='card-title']")
parent=driver.find_elements(By.XPATH,"//div[@class='card h-100']")

for child in parent:
    nameofmobile=child.find_element(By.XPATH,"./div/h4").text
    print(nameofmobile)
    if nameofmobile == "Blackberry":
        child.find_element(By.XPATH,"./div/button").click()
# for item in listOfPhone:
#     name=item.text
#     print(name)

driver.find_element(By.XPATH,"//a[@class='nav-link btn btn-primary']").click()
driver.find_element(By.XPATH,"//button[@class='btn btn-success']").click()
driver.find_element(By.ID,"country").send_keys("ind")
WebDriverWait(driver,10).until(expected_conditions.presence_of_element_located((By.LINK_TEXT,"India"))).click()
driver.find_element(By.XPATH,"//label[@for='checkbox2']").click()
driver.find_element(By.XPATH,"//input[@type='submit']").click()
msg=driver.find_element(By.XPATH,"//div[@class='alert alert-success alert-dismissible']").text
assert "Success" in msg
time.sleep(2)


