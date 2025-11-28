import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

def test_sort(browserIntance):
    driver=browserIntance
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    driver.maximize_window()
    time.sleep(2)
    ScreenSortedveg=[]
    driver.find_element(By.XPATH,"//span[text()='Veg/fruit name']").click()
    screenSortedVegElement=driver.find_elements(By.XPATH,"//tr/td[1]")
    for veg in screenSortedVegElement:
        ScreenSortedveg.append(veg.text)
    codeSortedveg=ScreenSortedveg.copy() # first it need to copy the result in to empty list so that later from the sort function it can manipulate the list
    ScreenSortedveg.sort()
    assert codeSortedveg == ScreenSortedveg
