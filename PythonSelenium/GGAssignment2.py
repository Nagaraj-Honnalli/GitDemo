# Place prior list of product names and at run time grab list of products names and compare with prior list

import time
from unittest import expectedFailure

from selenium import webdriver
# Chrome driver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

# Chrome
service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

# Implicit wait is where some elements takes time to come up or to load
# implicit wait = 15 - but if any particular element not found test will wait for 15 sec and then it will fail
# bcz of one element taking 20 sec to load, declaring implicit wait is 20 is bad
# we are wasting time even we know that element is not present
# explicit wait - we can target particular element and we can set exclusively that particular element 15 sec

driver.implicitly_wait(2)
# explicit wait below
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()

driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("ber")
# here we are adding time.sleep(2) bcz above line returns list and list can be empty, and implicit will not work for list
# this is the only exceptional case for implicit wait
# Because find_elements (plural) returns a list, it technically "succeeds" even if it finds zero items—it just hands
# you an empty box []. Since there was no error, the Implicit Wait never wakes up to help you.
time.sleep(2)

results = driver.find_elements(By.XPATH, "//div[@class='products']/div")   # all products displayed taking in one variable to iterate
count = len(results)
assert count > 0                       # products count is always should be greater than 0

# Assignment
expectedList = ["Cucumber - 1 Kg", "Raspberry - 1/4 Kg", "Strawberry - 1/4 Kg"]
actualList = []
for prod in results:
    actualList.append(prod.find_element(By.CSS_SELECTOR, "h4.product-name").text)

print(expectedList)
print(actualList)
assert expectedList == actualList

# Chaining f web element to child web element
# results already having till //div[@class='products']/div"
# here we are not saying driver. which is having access to entire web page , result.find_element having access to only particular block on web page
for result in results:
    result.find_element(By.XPATH, "div/button").click()     # it will search button from all 3 products and click 'add to kart button' on how many products displayed for every products

driver.find_element(By.CSS_SELECTOR, "img[alt='Cart']").click()  # clicking on Cart button
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()   # clicking on checkout

# Sum of product validation
prices = driver.find_elements(By.CSS_SELECTOR, 'tr td:nth-child(5) p')
sum = 0
for price in prices:
    sum = sum + int(price.text)   # 48+160+180 iteratively  # here price.text is string need to convert to int
print(sum)
# comparing sum with total amount displayed on web page
totalAmount = int(driver.find_element(By.CSS_SELECTOR, '.totAmt').text)  # converting to int bcz it will return str
assert sum == totalAmount

# time.sleep(3)            # instead of multiple sleep we will use wait mechanism in selenium
# we should not use this sleep we should use implicit and explicit wait
driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promobtn").click()

# explicit wait for particular element
wait = WebDriverWait(driver, 10)  # it will proceed if it finds on 3 sec
# it will wait but for what that we have to give like below
# presence particular CSSSelector element located on the web page
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".promoInfo")))
print(driver.find_element(By.CLASS_NAME, "promoInfo").text)

Total_After_Discount = float(driver.find_element(By.CSS_SELECTOR, '.discountAmt').text)
print(Total_After_Discount)
assert Total_After_Discount < totalAmount