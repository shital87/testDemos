import pytest

@pytest.mark.usefixtures("setup")
@pytest.mark.usefixtures("dataload")

class TestClassA:
    def test_first_program(self):
        print("I am the Second one to execute")
    def test_print_data(self,dataload):
        print(dataload)
        print(dataload[1])