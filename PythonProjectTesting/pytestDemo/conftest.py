import pytest


@pytest.fixture()
def setup():
    print("I am the first one to execute") # to invoke the browser
    yield
    print("I am the last one to execute") # to close the browser

@pytest.fixture()
def dataload():
    print("I have the dataload")
    return ("Prital","Chintawar")
#
# @pytest.fixture(params=["chrome","firefox"])
# def crossBrowser(request):
#     return request.param


@pytest.fixture(params=["chrome", "firefox"])
def crossBrowser(request):
    return request.param


