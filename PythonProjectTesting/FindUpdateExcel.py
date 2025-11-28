import openpyxl
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

def ReadUpdateExcel(filepath,name,price,updatedprice):
    workbook=openpyxl.load_workbook(filepath)
    book=openpyxl.load_workbook(filepath)
    sheet=book.active
    dict={}
    for i in range(1,sheet.max_row+1):#row
        for j in range(1,sheet.max_column+1):#col
            if(sheet.cell(row=i,column=j).value==price):
                dict["ColNum"]=j
            if(sheet.cell(row=i,column=j).value==name):
                dict["rowNum"]=i
    #print(sheet.cell(dict["rowNum"],dict["ColNum"]).value)
    sheet.cell(dict["rowNum"], dict["ColNum"]).value=updatedprice
    book.save(filepath)

service=Service("C:\\Users\\pritalc\\chromedriver\\chromedriver-win64\\chromedriver.exe")
driver=webdriver.Chrome(service=service)
driver.implicitly_wait(2)
name="Apple"
newprice=999
driver.get("https://rahulshettyacademy.com/upload-download-test/")
driver.find_element(By.ID,'downloadButton').click()

ReadUpdateExcel(filepath="C:\\Users\\pritalc\\Downloads\\download.xlsx",name="Apple",price="price",updatedprice=newprice)


upload=(driver.find_element(By.XPATH,"//input[@type='file']"))
upload.send_keys("C:\\Users\\pritalc\\Downloads\\download.xlsx")
textlocated=(By.CSS_SELECTOR,".Toastify__toast-body div:nth-child(2)")
WebDriverWait(driver,10).until(expected_conditions.visibility_of_element_located(textlocated))
print(driver.find_element(*textlocated).text)
priceColNum=driver.find_element(By.XPATH,"//div[text()='Price']").get_attribute("data-column-id")
actualprice=driver.find_element(By.XPATH,"//div[text()='"+name+"']/parent::div/parent::div/div[@id='cell-"+priceColNum+"-undefined']").text
assert int(actualprice) == newprice

time.sleep(2)








