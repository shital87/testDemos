import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

service=Service("C:\\Users\\pritalc\\chromedriver\\chromedriver-win64\\chromedriver.exe")
driver=webdriver.Chrome(service=service)
driver.implicitly_wait(2)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()
driver.find_element(By.CSS_SELECTOR,"input[type='search']").send_keys("ber")
time.sleep(2)
results=driver.find_elements(By.XPATH,"//div[@class='products']/div")
# results=driver.find_elements(By.XPATH,"//div[@class='product']/div[@class='product-action']")
print(len(results))

for result in results:
    result.find_element(By.XPATH,"./div/button").click()
driver.find_element(By.XPATH,"//img[@alt='Cart']").click()
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()
driver.find_element(By.XPATH,"//input[@class='promoCode']").send_keys('rahulshettyacademy')
driver.find_element(By.XPATH,"//button[text()='Apply']").click()
wait=WebDriverWait(driver,10)
#wait.until(expected_conditions.presence_of_element_located((By.XPATH,"//span[@class='promoInfo']")))
wait.until(expected_conditions.presence_of_element_located((By.XPATH, "//span[@class='promoInfo']")))
text=driver.find_element(By.XPATH,"//span[text()='Code applied ..!']").text
assert text == 'Code applied ..!'