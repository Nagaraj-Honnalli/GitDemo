from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# to run test cases in headless mode we need to add some options to the chrome driver
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("headless")   # to run in headless mode -> it will run the test cases in background without opening the browser window
chrome_options.add_argument("--ignore-certificate-errors")   # to ignore certificate errors


service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj,options=chrome_options)

driver.implicitly_wait(2)

# frames are html documents embedded inside another html document. We can switch to frames using index, name or id and web element
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

# Javascript is used to perform some operations which are not possible through selenium. We can execute javascript using execute_script method of webdriver
# ex: scroll, click, get text, etc
driver.execute_script("window.scrollBy(0,document.body.scrollHeight);")  # scroll to bottom of the page
driver.execute_script("window.scrollBy(0,500)")   # scroll down by 500 pixels

driver.get_screenshot_as_file("screenshot.png")   # to take screenshot of the page and save it in the specified location