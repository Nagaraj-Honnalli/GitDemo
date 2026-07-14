import time

from selenium import webdriver
# Chrome driver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Chrome
service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://rahulshettyacademy.com/client/")
driver.maximize_window()

# if the html has anchor <a tag than that is a link
# Selector by linktext
driver.find_element(By.LINK_TEXT, "Forgot password?").click()

# writing xpath from tags -> travel from parent to child path
# parent child traversing using xpath
# ex: //form/div[1]/input
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("demo@gmail.com")

# parent child traversing using xpath
# give space instead of /
# form div:nth-child(2) input
driver.find_element(By.CSS_SELECTOR, "form div:nth-child(2) input").send_keys("Hello@1234")

driver.find_element(By.CSS_SELECTOR, "input[id='confirmPassword']").send_keys("Hello@1234")

# xpath -> based upon text on element
#driver.find_element(By.XPATH, "//button[@type='submit']").click()
driver.find_element(By.XPATH, "//button[text()='Save New Password']").click()

time.sleep(3)