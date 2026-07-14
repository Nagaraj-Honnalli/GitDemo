import time

from selenium import webdriver
from selenium.webdriver import ActionChains
# Chrome driver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Chrome
service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.implicitly_wait(2)

driver.get("https://the-internet.herokuapp.com/windows")
driver.maximize_window()

driver.find_element(By.LINK_TEXT, "Click Here").click()
# Selenium doesn't have access to child window
# it will fail because driver have no clue of child window
# we have to switch
windowOpened = driver.window_handles              # will get all the window which got opened and put in one list order wise
driver.switch_to.window(windowOpened[1])          # we wanted to go to child window of index at 1
print(driver.find_element(By.TAG_NAME, "h3").text)  # child window
driver.close()                                    # closes child window here control in child window
driver.switch_to.window(windowOpened[0])
assert "Opening a new window" == driver.find_element(By.TAG_NAME, "h3").text  # parent window

