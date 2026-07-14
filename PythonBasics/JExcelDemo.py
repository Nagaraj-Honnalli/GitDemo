import openpyxl

# to open the xl sheet
book = openpyxl.load_workbook("C:\\Users\\LENOVO\\PycharmProjects\\PythonLearning\\PythonBasics\\PythonDemo.xlsx")

print("Available sheets:", book.sheetnames)

# to get control to active sheet from main cl sheet
sheet = book.active
print("Active sheet:", sheet.title)

# to read data from particular row and column
cell = sheet.cell(row=1, column=2)
print(cell.value)

# to add value to the particular row and column
sheet.cell(row=2, column=2).value = "Rahul"
# to print the value which we have added in the above step
print(sheet.cell(row=2, column=2).value)

# to get the maximum number of rows and columns in the sheet
print("Max rows:", sheet.max_row)
print("Max columns:", sheet.max_column)

# another way to read the data from particular row and column
print(sheet["A5"].value)

# to print all the data from the sheet
# to print all 1st column data
for i in range(1, sheet.max_row+1):
    print(sheet.cell(row=i, column=1).value)

# to print all data from the sheet
for i in range(1, sheet.max_row+1):
    for j in range(1, sheet.max_column+1):
        print(sheet.cell(row=i, column=j).value)
    print()  # to move to the next line after printing each row


print("--------------------------------------------------")
# to print only the data for TestCase2 row
for i in range(1, sheet.max_row+1):
    if sheet.cell(row=i, column=1).value == "TestCase2":  # to check if the cell value is "TestCase2"
        for j in range(1, sheet.max_column+1):
            print(sheet.cell(row=i, column=j).value)

print("--------------------------------------------------")
# to get data and store it in the form of dictionary
Dict = {}
for i in range(1, sheet.max_row+1):
    if sheet.cell(row=i, column=1).value == "TestCase2":  # to check if the cell value is "TestCase2"
        for j in range(1, sheet.max_column+1):
            # Dict["firstname"] = "Rahul"
            Dict[sheet.cell(row=1, column=j).value] = sheet.cell(row=i, column=j).value

print("Dictionary:", Dict)