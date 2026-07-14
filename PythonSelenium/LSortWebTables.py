from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


# Chrome
service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.implicitly_wait(2)

# frames are html documents embedded inside another html document. We can switch to frames using index, name or id and web element
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
driver.maximize_window()

browserSortedVeggies = []

driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()   # to click on the column header to sort the table

veggieWebElements = driver.find_elements(By.XPATH, "//tr/td[1]")
for veggie in veggieWebElements:
    browserSortedVeggies.append(veggie.text)
print(browserSortedVeggies)

originalSortedVeggies = browserSortedVeggies.copy()   # to create a copy of the original list

browserSortedVeggies.sort()

assert browserSortedVeggies == originalSortedVeggies


