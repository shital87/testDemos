#test_ need to added at first or last
# to run from cmd py.test -v -s (-v for getting the verbose and -s for print statement output
# to run specific file py.test filename -v -s (you should be on the same path where the file is present)
# py.test -k creditcard -v -s  ---> this will execute only those test cases which has the tag name credit
# py.test -m used to run marked test cases this is useful when you want to run the script from regression or smoke
# skip test used to skip the perticular test
# xfail used when you dont want to show this in report
# fixture is nothing but before and after method to invoke and quit browser
# conftest file can have fixture
# you can all pass the fixture at class level so that you dont need to add fixture name to all methods
# Test word is manadtory for class

import pytest
# @pytest.mark.skip
# @pytest.mark.smoketest
#@pytest.mark.xfail
# def test_first_credit_program():
#     a=2
#     b=4
#     assert a+b == 6 ,"not adding correctly"
#     print("test_firstProgram")
#
# def test_second_program():
#     a = 2
#     b = 4
#     assert a + b == 8, "not adding correctly"
#     print("test_second_program")

# @pytest.mark.usefixtures("crossBrowser")
# def test_first_program(crossBrowser):
#     print(crossBrowser)

def test_crossbrowser(crossBrowser):
    print(crossBrowser)