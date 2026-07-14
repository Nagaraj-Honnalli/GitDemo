from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# different methods to invoke the browser
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("--start-maximized")   # to start the browser in maximized mode
chrome_options.add_argument("--incognito")   # to start the browser in incognito mode
chrome_options.add_argument("--headless")   # to start the browser in headless mode -> it will run the test cases in background without opening the browser window
chrome_options.add_argument("--ignore-certificate-errors")   # to ignore certificate errors

service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj, options=chrome_options)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

print(driver.title)
