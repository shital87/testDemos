import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/windows")
driver.maximize_window()
driver.implicitly_wait(2)
driver.find_element(By.LINK_TEXT,"Click Here").click()
time.sleep(2)
window=driver.window_handles
driver.switch_to.window(window[1])
assert driver.find_element(By.TAG_NAME,"h3").text == "New Window"
driver.switch_to.window(window[0])
assert driver.find_element(By.TAG_NAME,"h3").text == "Opening a new window"
