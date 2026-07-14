# open the file using pyton to read or write
# and have to assign it to variable
file = open("test.txt")    # single or double quote
# to read all contents of file
# print(file.read())
# to read only few characters, we can read n numer characters
# print(file.read(5))  # from line to line one char

# read line by line -> read one single line at a time
# print(file.readline()) # will read 1st line
# print(file.readline())  # will read 2nd line because pointer now is at 2nd line

# interview questions
# read all contents using line by line using readline method
# if 100 lines we can write 1000 time above code
# we can iterate all line
# line = file.readline()
# while line != "":   # when it is blank that means we reached last line
#     print(line)
#     line = file.readline()


# one more important method
# each and every line will store in a list
content = file.readlines()  # for i in file.readlines()
for i in content:
    print(i)

file.close()    # to avoid memory leakage