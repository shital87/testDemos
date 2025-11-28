from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Path to your ChromeDriver (update this if needed)
service = Service("C:\\Users\\pritalc\\chromedriver\\chromedriver-win64\\chromedriver.exe")

# Initialize Chrome browser
driver = webdriver.Chrome(service=service)

# Open Amazon
driver.get("https://www.amazon.in")

# Maximize the window
driver.maximize_window()
print(driver.title)
print(driver.current_url)

print("Amazon opened successfully!")

# Optional: Wait and then close
driver.quit()
