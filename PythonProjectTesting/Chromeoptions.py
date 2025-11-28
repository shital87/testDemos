from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
options=webdriver.ChromeOptions()
options.add_argument("start-maximized")
options.add_argument("headless")
options.add_argument("--ignore-certificate-errors--")
service =Service("C:\\Users\\pritalc\\chromedriver\\chromedriver-win64\\chromedriver.exe")
driver=webdriver.Chrome(service=service,options=options)
driver.maximize_window()
driver.get("https://www.google.com")
print(driver.title)
