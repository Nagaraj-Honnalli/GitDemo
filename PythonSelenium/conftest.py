import pytest
import os
from selenium import webdriver
driver = None


# to register what option we need from command line
def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )
# here default="chrome" -> if we are not sending anything from command then default argument will be sent
# help="browser selection" -> just an info about what we are doing/sending here

@pytest.fixture(scope="function")
def browserInstance(request):
    global driver
    browser_name = request.config.getoption("browser_name")        # whatever we are sending from commandline that will be stored in browser_name
    if browser_name == "chrome":
        driver = webdriver.Chrome()
        driver.implicitly_wait(5)
    elif browser_name == "firefox":
        driver = webdriver.Firefox()
    elif browser_name == "edge":
        driver = webdriver.Edge()

    driver.implicitly_wait(4)
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    yield driver                                                    # who ever calling this function they will get this browser
    driver.close()                                                  # post test function execution # whatever we are writing after yield that will execute after test completion # best for teardown


# to generate screenshot on failure
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.failed and not xfail) or (report.skipped and xfail):
            # Define report directory relative to conftest.py
            reports_dir = os.path.join(os.path.dirname(__file__), 'reports')
            if not os.path.exists(reports_dir):
                os.makedirs(reports_dir)

            # Create a safe filename from the test node ID
            file_name = report.nodeid.replace("::", "_").replace("/", "_") + ".png"
            destination_file = os.path.join(reports_dir, file_name)

            # Capture the screenshot using the global driver
            _capture_screenshot(destination_file)

            # Only add to report if the file was successfully created
            if os.path.exists(destination_file):
                # IMPORTANT: Use the filename ONLY (relative path) because
                # report.html is also inside the 'reports' folder.
                html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>' % file_name
                extra.append(pytest_html.extras.html(html))

        report.extra = extra


def _capture_screenshot(file_name):
    global driver
    if driver:
        driver.save_screenshot(file_name)