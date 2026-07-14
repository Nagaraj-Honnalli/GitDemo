from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

# to update xl sheet value automatically
# learbed in xl handeling python
import openpyxl

def update_excel_data(file_path, searchTerm, colName, new_value):    # just putting all excel actions in one method
    book = openpyxl.load_workbook(file_path)
    sheet = book.active
    Dict = {}
    # to find out the row where is price
    for i in range(1, sheet.max_column+1):
        if sheet.cell(row=1, column=i).value == colName:      # row is always 1 bcz we know that cow titile alwasys in 1st row  
            Dict["col"] = i

    # to find out the row where is Apple
    for i in range(1, sheet.max_row+1):
        for j in range(1, sheet.max_column+1):
            if sheet.cell(row=i, column=j).value == searchTerm:  # to check if the cell value is "Apple"
                Dict["row"] = i

    sheet.cell(row=Dict["row"], column=Dict["col"]).value = new_value # to edit the value of the cell with row number and column number
    book.save(file_path) # to save the changes in the excel sheet




file_path = "C:\\Users\\LENOVO\\Downloads\\download.xlsx"  # specify the path of the file you want to upload

fruit_name = "Apple"
new_value = "1000"

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/upload-download-test/index.html")

driver.find_element(By.ID, "downloadButton").click()

# edit the value of the cell with row number and column number
update_excel_data(file_path, fruit_name, "price", new_value)

# to upload the file we have to give the path of the file which we want to upload   
# for that type="file" input tag should be there in html code of the page if not we have to ask to developer to add that attribute in html code of the page
file_input = driver.find_element(By.CSS_SELECTOR, "input[type='file']")
file_input.send_keys(file_path)  # to upload the file we have to give the path of the file which we want to upload

# after uploading we need to verify that the file is uploaded successfully or not
wait = WebDriverWait(driver, 5)
toast_locator =  (By.CSS_SELECTOR, ".Toastify__toast-body div:nth-child(2)")  # to get the toast message element
wait.until(expected_conditions.visibility_of_element_located(toast_locator))  # wait until the element with id "uploadedFilePath" is visible

print(driver.find_element(*toast_locator).text)  # to get the text of the toast message

priceColumn = driver.find_element(By.XPATH, "//div[text()='Price']").get_attribute("data-column-id")  # to get the value of data-column attribute of the element with text "Price"
# from child to parent traversal
actual_price = driver.find_element(By.XPATH, "//div[text()='"+fruit_name+"']/parent::div/parent::div/div[@id='cell-"+priceColumn+"-undefined']").text
assert actual_price == new_value