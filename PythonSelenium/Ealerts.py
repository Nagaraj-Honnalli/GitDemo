import time

from selenium import webdriver
# Chrome driver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

name = "Rahul"
# Chrome
service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

# varifying alerts
driver.find_element(By.CSS_SELECTOR, "#name").send_keys(name)   # sending variable name="Rahul" declared above
driver.find_element(By.ID, "alertbtn").click()                  # clicking alert button
# we don't have driver access to javascript popups alerts message
# we have to switch to browser to alert mode
alert = driver.switch_to.alert                # this object only focus on alerts not on any browser level
alertText = alert.text                        # grab text from alerts popup
print(alertText)
assert name in alertText                      # varifying  name="Rahul" in alertText or not
alert.accept()                                # helps to click on 'OK' button
#alert.dismiss()                              # when cancel on no button available



