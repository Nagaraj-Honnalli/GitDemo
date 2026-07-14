from selenium import webdriver
from selenium.webdriver import ActionChains
# Chrome driver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

# Chrome
service_obj = Service("C:/Users/LENOVO/Documents/chromedriver/chromedriver-win32/chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)

driver.implicitly_wait(2)

# frames are html documents embedded inside another html document. We can switch to frames using index, name or id and web element
driver.get("https://the-internet.herokuapp.com/iframe")
driver.maximize_window()

driver.switch_to.frame("mce_0_ifr")   # mce_0_ifr is the id of the frame. We can also use name or index to switch to frame
driver.find_element(By.ID, "tinymce").clear()
driver.find_element(By.ID, "tinymce").send_keys("I am able to automate frames")

driver.switch_to.default_content()  # to switch back to main page
print(driver.find_element(By.CSS_SELECTOR, "h3").text())