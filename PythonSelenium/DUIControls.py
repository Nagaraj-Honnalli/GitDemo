import time

from selenium import webdriver
# Chrome driver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Chrome
service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

time.sleep(5)
# Check box
# order or position may change
# (//input[@type='checkbox']) - list of 3 elements we are storing in checkboxes
# we wanted to click on option2 checkbox
# check boxes we select multiple
checkboxes = driver.find_elements(By.XPATH,"//input[@type='checkbox']")
for checkbox in checkboxes:
    if checkbox.get_attribute("value") == "option2":
        checkbox.click()
        # to confirm weather it is selected or not -> will return true if it is selected otherwise false
        assert checkbox.is_selected()
        break

time.sleep(5)

# For radio button
# Radio buttons only anyone we can select
# here order or position will not change
radiobuttons = driver.find_elements(By.CSS_SELECTOR, ".radioButton")  # CSSSElector based on class name
# for radiobutton in radiobuttons:
#     if radiobutton.get_attribute("value") == "radio2":
#         radiobutton.click()
#         assert radiobutton.is_selected()
#         break

# we can simply go with below code because position of radio buttons will not be changed
radiobuttons[2].click()
assert radiobuttons[2].is_selected()

time.sleep(5)
assert driver.find_element(By.ID, "displayed-text").is_displayed()
driver.find_element(By.ID, "hide-textbox").click()
# below should be assert not because code will return false bcz we are clicking hide button
# negation in assertion
assert not driver.find_element(By.ID, "displayed-text").is_displayed()

time.sleep(5)