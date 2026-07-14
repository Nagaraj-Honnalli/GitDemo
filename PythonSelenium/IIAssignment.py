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

driver.get("https://rahulshettyacademy.com/loginpagePractise/")
driver.maximize_window()

driver.find_element(By.LINK_TEXT, "Free Access to InterviewQues/ResumeAssistance/Material").click()
windowOpened = driver.window_handles
driver.switch_to.window(windowOpened[1])
text = driver.find_element(By.XPATH, "//div//p[2]").text
splitedText = text.split("at ")
splitedText2 = splitedText[1].split(" with")
driver.close()
driver.switch_to.window(windowOpened[0])
driver.find_element(By.ID, "username").send_keys(splitedText2[0])
driver.find_element(By.ID, "password").send_keys("12345")
driver.find_element(By.ID, "signInBtn").click()

wait = WebDriverWait(driver, 10)
error_message_element = wait.until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".alert-danger")))
print(error_message_element.text)
