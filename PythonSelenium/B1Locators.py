import time

from selenium import webdriver
# Chrome driver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

# Chrome
service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()

# to enter email in email edit box
# Locators -> ID, Xpath, CSSSelectors, Classname, name, linktext
# finding element of web page by which locator we have mention
# and here we are finding element by name and entering values for that -> send_keys
# if multiple element has same name then selenium get confused so take which one is unique
# name, id and classname defined in html page by developers not in our hand
# xpath and css can be created/construct for any element on the page to follow some command
# id stand unique in most element better to go with that
driver.find_element(By.NAME, "email").send_keys("hello@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("12345")
driver.find_element(By.ID, "exampleCheck1").click()   # to click on check box

# CSSSelector  -> we don't need // and @
# tagname[attribute='value'] -> input[type='submit'] -> customize CSSSelector -> input[value='Submit']
driver.find_element(By.CSS_SELECTOR, "input[name='name']").send_keys("Rahul")

#CSS based on -> #id -> also will turnout to CSSSelector
#Css based on -> .classname -> also will turnout to CSSSelector
# CSS on based upon id
# Selecting radio button
driver.find_element(By.CSS_SELECTOR, "#inlineRadio1").click()

time.sleep(3)
# Static dropdowns - where dropdown values are fixed, always start with select tag in web element -> Use Select class
# Dynamic dropdowns - where dropdown values will be displayed based on search value -> auto suggestive dropdowns -> in CDropdowns file
# Static dropdowns
dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_visible_text("Female")     # based on text displayed
time.sleep(3)
dropdown.select_by_index(0)                     # based on index
#dropdown.select_by_value()                     # if values tag is available for element

# to create xpath for any element
# //tagname[@attribute='value']  -> //input[@type='submit'] -> customize xpath -> //input[@value='Submit']
# ex: to click on submit button because there is no other except classname
driver.find_element(By.XPATH, "//input[@type='submit']").click()

# after clicking we are validating text, grabing text and storing in variable and validating
message = driver.find_element(By.CLASS_NAME, "alert-success").text
print(message)
# test should have assertion fpr validation
# if it display other message test should fail -> checking "Success" word present in message variable
assert "Success" in message   # test will fail if that text not present in whole text


# using xpath if multiple elements identified then we can use indexing
#(//input[@type="text"])[3] -> because of 3 input taking box it will say 3 elements found with same xpath so in that case we can use indexing
# here we wanted 3rd element so [3] index
driver.find_element(By.XPATH, "(//input[@type='text'])[3]").send_keys("helloagain")
# to clear everything we have provided data
driver.find_element(By.XPATH, "(//input[@type='text'])[3]").clear()


time.sleep(2)