import json
import time
import pytest
from PageObject.login import LoginPage
test_data_path="C:\\Users\\sspad\\PycharmProjects\\PythonProjectTesting\\PythonProjectTesting\\Data\\test_e2eFramework.json"
with open(test_data_path) as f:
    test_data=json.load(f)
    test_list=test_data["data"]
@pytest.mark.smoke
@pytest.mark.parametrize("test_list_item",test_list)
def test_e2e(browserIntance,test_list_item):
    driver=browserIntance
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    loginpage=LoginPage(driver)
    print(loginpage.getTitle())
    shop=loginpage.login(test_list_item["username"],test_list_item["Password"])
    shop.clickShopLink()
    shop.add_to_cart(test_list_item["productname"])
    print(shop.getTitle())
    success=shop.go_to_cart()
    success.clickOnCheckoutBtn()
    success.searchandSelectContry("ind")
    success.clickCheckboxnSubmitBtn()
    msg=success.verifySuccessMsg()
    assert "Success" in msg
    time.sleep(2)
