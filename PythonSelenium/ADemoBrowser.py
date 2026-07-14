import time

from selenium import webdriver
from selenium.webdriver.ie.service import Service

# webdriver is class from selenium package/library
# in webdriver class many methods are there if we want to execute test using Chrome browser then method called chrome

# our selenium webdriver directly will not invoke chrome browser between these 2 there is something called Chrome driver service
# this chrome driver will play key role it will not give direct permission to selenium webdriver to invoke and perform action
# for every chrome browser version released there is relevant one chrome driver version/service also
# 1st you talk to chrome driver give all your code to chrome driver
# chrome driver will scan command and execute in chrome browser
# by default
driver = webdriver.Chrome()   # creating one variable because now all control is on variable we can play with that
# driver = webdriver.Firefox() # gecko driver
# driver = webdriver.Edge()   # Edge driver
# to hit any website on browser
driver.get("https://rahulshettyacademy.com")

# in company there is some restriction vpn where it fails to download drivers like Chrome driver or Chrome is older version
# in that case we can manually download Chrome driver pass that as an argument
# there is Service method -> in bracket we have to give path where we have downloaded Chrome driver
# creating obj for Service for class
# service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
# driver = webdriver.Chrome(service=service_obj)
# driver.get("https://rahulshettyacademy.com")

# to maximise window
driver.maximize_window()
# to know the title of webpage
print(driver.title)
# to know the current url
print(driver.current_url)



# time is class in python library it will make script 2 seconds wait before it complete with exit code 0
time.sleep(2)



# Code
import time
# from selenium import webdriver
#
# driver = webdriver.Chrome()
#
# driver.get("https://rahulshettyacademy.com")
# driver.maximize_window()
# print(driver.title)
# print(driver.current_url)
# time.sleep(2)