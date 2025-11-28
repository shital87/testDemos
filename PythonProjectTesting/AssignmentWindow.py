import re
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/loginpagePractise/")
driver.maximize_window()
driver.implicitly_wait(2)
driver.find_element(By.LINK_TEXT,"Free Access to InterviewQues/ResumeAssistance/Material").click()
time.sleep(2)
windows=driver.window_handles
driver.switch_to.window(windows[1])
textmsg=driver.find_element(By.XPATH,"//p[@class='im-para red']").text
pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
emails = re.findall(pattern, textmsg)
time.sleep(2)
driver.switch_to.window(windows[0])
driver.find_element(By.XPATH,"//input[@id='username']").send_keys(emails[0])
driver.find_element(By.XPATH,"//input[@id='password']").send_keys("password")
driver.find_element(By.XPATH,"//input[@id='signInBtn']").click()
wait=WebDriverWait(driver,10)
wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@class='alert alert-danger col-md-12']/strong")))
var=driver.find_element(By.XPATH,"//div[@class='alert alert-danger col-md-12']").text
print(var)

