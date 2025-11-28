import pytest

from pytestDemo.conftest import crossBrowser


@pytest.mark.usefixtures("setup")
@pytest.mark.usefixtures("crossBrowser")
class TestClassTwo:

    def test_first_program(self,crossBrowser):
        print("1")
        print(crossBrowser)
        #return "First Program"

    def test_second_program(self):
        print("2")
        return "second Program"

    def test_third_program(self):
        print("3")
        return "third Program"

    def test_fourth_program(self):
        print("4")
        return "fourth Program"
obj = TestClassTwo()
print(obj.test_first_program(crossBrowser))
print(obj.test_second_program())

