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
items=["Cucumber - 1 Kg","Raspberry - 1/4 Kg","Strawberry - 1/4 Kg"]
ActualItem=[]
driver.find_element(By.CSS_SELECTOR,"input[type='search']").send_keys("ber")
time.sleep(2)
results=driver.find_elements(By.XPATH,"//div[@class='products']/div")

for result in results:
    ActualItem.append((result.find_element(By.XPATH, "./h4[@class='product-name']")).text)
    result.find_element(By.XPATH,"./div/button").click()
print(ActualItem)
assert ActualItem == items
driver.find_element(By.XPATH,"//img[@alt='Cart']").click()
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()
prices=driver.find_elements(By.CSS_SELECTOR,"tr td:nth-child(5) p")
sum=0
for price in prices:
    sum=sum+ int (price.text)

actualamt=int(driver.find_element(By.XPATH,'//span[@class="totAmt"]').text)
assert actualamt == sum
driver.find_element(By.XPATH,"//input[@class='promoCode']").send_keys('rahulshettyacademy')
driver.find_element(By.XPATH,"//button[text()='Apply']").click()
wait=WebDriverWait(driver,10)
#wait.until(expected_conditions.presence_of_element_located((By.XPATH,"//span[@class='promoInfo']")))
wait.until(expected_conditions.presence_of_element_located((By.XPATH, "//span[@class='promoInfo']")))
text=driver.find_element(By.XPATH,"//span[text()='Code applied ..!']").text
assert text == 'Code applied ..!'
dicAmtamt=float(driver.find_element(By.XPATH,"//span[@class='discountAmt']").text)
print(dicAmtamt)
assert dicAmtamt <= actualamt


