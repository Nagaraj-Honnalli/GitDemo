from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from utils.browserutils import BrowserUtils


class Checkout_Confirmation(BrowserUtils):                   # inheritance
    # locators
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.checkout_button = (By.XPATH, "//button[@class='btn btn-success']")
        self.country_input = (By.ID, "country")
        self.country_option = (By.LINK_TEXT, "India")
        self.checkbox = (By.XPATH, "//div[@class='checkbox checkbox-primary']")
        self.submit_button = (By.CSS_SELECTOR, "[type='submit']")
        self.success_message = (By.CLASS_NAME, "alert-success")


    # actions
    def checkout(self):
        self.driver.find_element(*self.checkout_button).click()  # to click on checkout button on checkout page


    def enter_delivery_address(self, countryName):
        self.driver.find_element(*self.country_input).send_keys(countryName)  # to enter text in country edit box
        # it will take some time to display the dropdown options after entering text in country edit box so we have to wait until dropdown options are visible
        # explicit wait -> to wait for particular element with particular condition
        wait = WebDriverWait(self.driver, 10)
        wait.until(expected_conditions.presence_of_element_located(self.country_option))  # wait until the element with link text "India" is visible
        self.driver.find_element(*self.country_option).click()  # to click on India
        self.driver.find_element(*self.checkbox).click()  # to click on checkbox
        self.driver.find_element(*self.submit_button).click()  # to click purchase button


    def validate_order(self):
        success_message = self.driver.find_element(*self.success_message).text  # to get the text of success message
        # partial assertion -> to check if the success message contains "Success! Thank you!"
        assert "Success! Thank you!" in success_message  # to check if the success message contains "Success"