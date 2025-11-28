import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("headless")
service=Service("C:\\Users\\pritalc\\chromedriver\\chromedriver-win64\\chromedriver.exe")
driver=webdriver.Chrome(service=service)
driver.implicitly_wait(2)
driver.get("https://rahulshettyacademy.com/AutomationPractice")
driver.execute_script("window.scrollBy(0,600);")
driver.execute_script("window.scrollBy(0,document.body.scrollHeight);")
time.sleep(5)
driver.get_screenshot_as_file("screenshot.png")
