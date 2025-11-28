import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
driver= None

def pytest_addoption(parser):
    parser.addoption("--browser", action="store",default="chrome",help="browser selection")

@pytest.fixture(scope="function")
def browserIntance(request):
    global driver
    browser=request.config.getoption("browser")
    options = Options()
    options.add_argument("--incognito")  # This enables incognito mode
    # options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    if browser=="chrome":
        # service = Service("C:\\Users\\pritalc\\chromedriver\\chromedriver-win64\\chromedriver.exe")
        # driver = webdriver.Chrome(service=service, options=options)
        driver = webdriver.Chrome(options=options)
    if browser=="firefox":
        #serice = Service("C:\\Users\\pritalc\\chromedriver\\chromedriver-win64\\chromedriver.exe")
        driver = webdriver.Firefox()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

@pytest.hookimpl( hookwrapper=True )
def pytest_runtest_makereport(item):
    """
        Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
        :param item:
        """
    pytest_html = item.config.pluginmanager.getplugin( 'html' )
    outcome = yield
    report = outcome.get_result()
    extra = getattr( report, 'extra', [] )

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr( report, 'wasxfail' )
        if (report.skipped and xfail) or (report.failed and not xfail):
            reports_dir = os.path.join( os.path.dirname( __file__ ), 'Report' )
            file_name = os.path.join( reports_dir, report.nodeid.replace( "::", "_" ) + ".png" )
            print( "file name is " + file_name )
            _capture_screenshot( file_name )
            if file_name:
                html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>' % file_name
                extra.append( pytest_html.extras.html( html ) )
        report.extras = extra

def _capture_screenshot(file_name):
    try:
        if driver:
            driver.get_screenshot_as_file(file_name)
    except Exception as e:
        print(f"Failed to capture screenshot: {e}")




