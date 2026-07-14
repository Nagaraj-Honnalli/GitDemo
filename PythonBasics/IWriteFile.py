# another way of opening file
# instead of opening and close file in separate lines
# we can open with -> with keyword

# r-> file is being opened in read mode
# w-> file is being opened in write mode

# task
# read file and store all the lines in list
# reverse the list
# write the list back to the file
with open('test.txt', 'r') as reader:
    content = reader.readlines()  # [abc, bvdsf, cat, dog, elephant]
    # reversed method to reverse contents of list
    # reversed(content)             # [elephant, dog, cat, bvdsf, abc]
    with open('test.txt', 'w') as writer:
        for line in reversed(content):
            writer.write(line)