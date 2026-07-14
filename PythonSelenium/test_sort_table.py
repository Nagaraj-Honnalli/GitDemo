from selenium.webdriver.common.by import By


def test_sort(browserInstance):
    driver = browserInstance
    browserSortedVeggies = []
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")

    driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()  # to click on the column header to sort the table

    veggieWebElements = driver.find_elements(By.XPATH, "//tr/td[1]")
    for veggie in veggieWebElements:
        browserSortedVeggies.append(veggie.text)
    print(browserSortedVeggies)

    originalSortedVeggies = browserSortedVeggies.copy()  # to create a copy of the original list

    browserSortedVeggies.sort()

    assert browserSortedVeggies == originalSortedVeggies


