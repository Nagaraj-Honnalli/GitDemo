import time

from selenium import webdriver
from selenium.webdriver import ActionChains
# Chrome driver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Chrome
service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.implicitly_wait(5)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

# there is class called actionsChains for mouse actions
action = ActionChains(driver)
# action.double_click(driver.find_element())
# action.click_and_hold()
# action.drag_and_drop()    # from source to destination to drag and drop
action.move_to_element(driver.find_element(By.ID, "mousehover")).perform()    # just mouse hover
action.context_click(driver.find_element(By.LINK_TEXT, "Top")).perform()      # to write click on web element

time.sleep(5)
# after mouse hover we want to clink on something
action.move_to_element(driver.find_element(By.LINK_TEXT, "Reload")).click()   # after moved to that element it will click