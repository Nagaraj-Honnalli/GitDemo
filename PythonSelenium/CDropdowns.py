import time

from selenium import webdriver
# Chrome driver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Chrome
service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
driver.maximize_window()

# Dynamic dropdowns
driver.find_element(By.ID, "autosuggest").send_keys("ind")
time.sleep(2)
# we should scan all values displayed after entering values "ind" from those values displayed we have to select any option we want
# we have to use for loop
# here we are using plural find_elements -> it will select all the elements with that matching by that CSSSelector
# but singular find_element -> will select element whatever element 1st from top left for below CSSelector
counties = driver.find_elements(By.CSS_SELECTOR, "li[class='ui-menu-item'] a")   # returns list of web elements
print(len(counties))
# to select one option from list we have to iterate through list
for country in counties:
    if country.text == "India":   # country.text -> getting every country text iteratively and matching with expected text and if it's matching we are selecting that value and break the loo[, there is no point of going further
        country.click()
        break

# to make sure that it is selected expected value or not
print(driver.find_element(By.ID, "autosuggest").text)   # it will not select any text -> bcz the text here coming is dynamically
# this kind of text we can not be retrieved using .text method
# to get text from .text method that text should be already present when application loaded from 1st time

# interview questions -> when select element dynamically(dynamic dropdown values) how do you extract value from that
text =  driver.find_element(By.ID, "autosuggest").get_attribute("value") # using this to retrieve that attribute called value
assert text == "dsdIndia"      # validating selected option is correct or not, it is selecting expected value or not
# test will fail if value is not matching with "India"
