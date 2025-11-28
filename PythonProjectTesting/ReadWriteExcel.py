import openpyxl
book=openpyxl.load_workbook("C:\\Users\\pritalc\\Desktop\\Pydemo.xlsx")
sheet=book.active
# print(sheet.max_row)
# print(sheet.max_column)
# print(book.sheetnames)
# print(sheet.cell(row=1,column=1).value)
# print(sheet.cell(row=2,column=2).value)
dik={}
for i in range(1,sheet.max_row+1):#row
    if sheet.cell(row=i,column=1).value=="TestCase2":
        for j in range(2,sheet.max_column+1):#col
            #print(sheet.cell(row=i,column=j).value)
            dik[sheet.cell(row=1,column=j).value]=sheet.cell(row=i,column=j).value
print(dik)





# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# service =Service("C:\\Users\\pritalc\\chromedriver\\chromedriver-win64\\chromedriver.exe")
# driver=webdriver.Chrome(service=service)
# driver.maximize_window()
# driver.get("https://www.google.com")
