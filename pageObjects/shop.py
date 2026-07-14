from selenium.webdriver.common.by import By

from pageObjects.checkout_confirmation import Checkout_Confirmation
from utils.browserutils import BrowserUtils


class ShopPage(BrowserUtils):                  # inheritance
    # locators
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.shop_link = (By.CSS_SELECTOR, "a[href*='shop']")          # # //a[contains(@href,"shop")]  or a[href*="shop"]  -> both are same
        self.product_carts = (By.XPATH, "//div[@class='card h-100']")
        self.checkout_button = (By.CSS_SELECTOR, "a[class*='btn-primary']")

    # actions -> add items to cart, go to the cart
    def add_product_to_cart(self, product_name):
        # # page object should not have any test specific data that has to be come from test
        # //a[contains(@href,"shop")]  or a[href*="shop"]  -> both are same
        self.driver.find_element(*self.shop_link).click()  # to click on shop link
        products = self.driver.find_elements(*self.product_carts)    # product carts

        # to get product title
        for product in products:  # finding webelement on all products and storing in product variable and then we are iterating through each product
            product_name = product.find_element(By.XPATH, "div/h4/a").text   # this are related to test case no need to centralize
            if product_name == product_name:  # to check if the product name is Blackberry, coming from test
                product.find_element(By.XPATH, "div/button").click()  # to click on add to cart button for that product

    # go to cart
    def goToCart(self):
        self.driver.find_element(*self.checkout_button).click()
        checkout_confirmation = Checkout_Confirmation(self.driver)
        return checkout_confirmation
