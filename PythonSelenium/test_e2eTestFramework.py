# framework design for OEndtoEndTest.py test
import json
import os
import sys

import pytest

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pageObjects.login import LoginPage

test_data_path = '../data/test_e2eTestFramework.json'
with open(test_data_path) as f:
    test_data = json.load(f)
    test_list = test_data["data"]

@pytest.mark.smoke      # to run with keyword
@pytest.mark.parametrize("test_list_item", test_list)    # this will run index wise run 2 times with different dataset from json bca in json we have 2 types of data
# pytest function  -> writing all code from OEndtoEndTest.py inside pytest function to convert it into pytest standards
def test_e2e(browserInstance, test_list_item):
    # we will get driver object from fixture conftest file browserInstance function
    driver = browserInstance
    driver.maximize_window()

    # call login page
    login_page = LoginPage(driver)
    print(login_page.getTitles())                       # because of inheritance
    shop_page = login_page.login(test_list_item["userEmail"], test_list_item["usernamePassword"])
    shop_page.add_product_to_cart(test_list_item["productName"])

    print(shop_page.getTitles())                        # because of inheritance
    # checkout
    checkout_confirmation = shop_page.goToCart()
    checkout_confirmation.checkout()
    checkout_confirmation.enter_delivery_address("ind")
    checkout_confirmation.validate_order()




