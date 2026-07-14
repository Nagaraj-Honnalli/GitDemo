from selenium import webdriver
# Chrome driver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

# Chrome
driver = webdriver.Chrome()  

driver.implicitly_wait(4)  # to wait for 5 seconds before throwing NoSuchElementException  -> global wait

driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()

# //a[contains(@href,"shop")]  or a[href*="shop"]  -> both are same
driver.find_element(By.CSS_SELECTOR, "a[href*='shop']").click()  # to click on shop link
products = driver.find_elements(By.XPATH, "//div[@class='card h-100']")

# to get product title
for product in products:    # finding webelement on all products and storing in product variable and then we are iterating through each product
    product_name = product.find_element(By.XPATH, "div/h4/a").text
    if product_name == "Blackberry":  # to check if the product name is Blackberry
        product.find_element(By.XPATH, "div/button").click()  # to click on add to cart button for that product

driver.find_element(By.CSS_SELECTOR, "a[class*='btn-primary']").click()  # to click on checkout button
driver.find_element(By.XPATH, "//button[@class='btn btn-success']").click()  # to click on checkout button on checkout page 
driver.find_element(By.ID, "country").send_keys("ind")  # to enter text in country edit box
# it will take some time to display the dropdown options after entering text in country edit box so we have to wait until dropdown options are visible
# explicit wait -> to wait for particular element with particular condition
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT, "India")))  # wait until the element with link text "India" is visible
driver.find_element(By.LINK_TEXT, "India").click()  # to click on India

driver.find_element(By.XPATH, "//div[@class='checkbox checkbox-primary']").click()  # to click on checkbox
driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()  # to click puchanse button

success_message = driver.find_element(By.CLASS_NAME, "alert-success").text  # to get the text of success message
# partial assertion -> to check if the success message contains "Success! Thank you!"
assert "Success! Thank you!" in success_message  # to check if the success message contains "Success"

driver.close()