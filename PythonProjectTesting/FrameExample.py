import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
driver.implicitly_wait(2)
driver.switch_to.frame("courses-iframe")
driver.find_element(By.XPATH,"(//a[@class='text-muted-foreground hover:text-primary transition-colors flex items-center gap-1 whitespace-nowrap'])[4]").click()
time.sleep(2)
driver.find_element(By.ID,"name").send_keys("Prital")
time.sleep(2)
driver.find_element(By.XPATH,"(//a[@class='text-muted-foreground hover:text-primary transition-colors flex items-center gap-1 whitespace-nowrap'])[4]").click()
driver.switch_to.default_content()
