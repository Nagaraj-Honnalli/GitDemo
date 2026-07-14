from selenium.webdriver.common.by import By

from pageObjects.shop import ShopPage
from utils.browserutils import BrowserUtils


class LoginPage(BrowserUtils):               # inheritance
    # locators
    def __init__(self, driver):                                         # constructor -> self is 1st arguments for every function and constructor inside class.
        super().__init__(driver)                                        # to initialize parent class constructor
        self.driver = driver
        self.username_input = (By.ID, "username")                       # packing parameter and sending, below we are unpacking by using * -> locators for login page instead of hard coding username and password we are sending from constructor, why we are adding it constructor -> if one more signup action is there that is also using same username and password if something change is future we need to update is both login and signup actions instead of that we are centraliging here
        self.password = (By.NAME, "password")                           # constructor will be automatically invoked when object of that class created
        self.sign_button = (By.ID, "signInBtn")

    # all actions for login page
    def login(self, username, password):
        self.driver.find_element(*self.username_input).send_keys(username)        # username_input scope is only within constructor to access it outside/global we can use self, self is instance of class any where inside class with this self we can use, * is for tuple breakdown and split into 2 parameter because findelement need to parameter not tuple
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.sign_button).click()

        # Instead of calling shop page after login page in main page we can call here itself
        # advantage no need to create object in main page for shop class
        # reducing steps in main page
        shopPage = ShopPage(self.driver)
        return shopPage
