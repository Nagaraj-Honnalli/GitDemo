import time

from selenium import webdriver
# Chrome driver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Chrome
service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

# Implicit wait is more like global timeout, on top of our script we will declare global timeout
# if any element is not shown on the page, it will wait a max of 5 seconds for that to show up.
# it will wait max 5 sec if any element found withing 2 seconds it identify and proceed, it will save 3 sec time
# but in time.sleep(5) it will wait for 5 sec no matter what
# Implicit wait applies for every line of code
driver.implicitly_wait(5)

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

# Chaining f web element to child web element
# results already having till //div[@class='products']/div"
# here we are not saying driver. which is having access to entire web page , result.find_element having access to only particular block on web page
for result in results:
    result.find_element(By.XPATH, "div/button").click()     # it will search button from all 3 products and click 'add to kart button' on how many products displayed for every products

driver.find_element(By.CSS_SELECTOR, "img[alt='Cart']").click()  # clicking on Cart button
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()   # clicking on checkout
# time.sleep(3)            # instead of multiple sleep we will use wait mechanism in selenium
driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promobtn").click()
# time.sleep(3)            # we should not use this sleep we should use implicit and explicit wait
print(driver.find_element(By.CLASS_NAME, "promoInfo").text)
