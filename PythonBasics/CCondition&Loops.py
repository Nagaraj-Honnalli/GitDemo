print("*************if condition***************")
# if condition
greeting = "Good morning"

a = 4
if a>2:
    print("Condition Matches")
    print("Second line")
else:
    print("Condition do not match")
print("if else condition code is completed")

print("*************for loop***************")
# for loop
# for loop helps to iterate each and every element from the list
# i is variable used to iterate it can be anything
obj = [2, 3, 5, 7, 9]
for i in obj:
    print(i)

print("****************************")
# to get multiple of each element from list
for j in obj:
    print(j*2)

print("****************************")
# sum of 1st 5 natural numbers 1+2+3+4+5 = 15
# loop through some set of numbers
summation = 0
for n in range(1, 6):   # range(i,j) = i to j-1 -> last index is exclusive
    summation = summation + n
print(summation)       # this should be outside of for loop otherwise sum will print after every iteration

print("****************************")
# for every loop jump 2 values
for k in range(1, 10, 2):
    print(k)

print("*************Skipping 1st index***************")
for m in range(10):   # from 0 to 9 # only when we have upper bond
    print(m)


print("*************While loop***************")
# while loop will check condition and keep on execution block of while until that condition becomes fales
# in for loop we will define fixed range
# if that condition is not true it will not go inside that while loop
# if condition is true it will go inside and execute until that condition becomes false
it = 4
while it > 1:   # loop will not end - run through infinite keep on execution because condition will not become false here
    print(it)
    it = it - 1   # here there is a chance to condition become false
print("While loop execution is done")
# to use while loop we should know in which cases condition becomes false also
# I don't want to print 3 -> hot to control loop at some point
num = 4
while num > 1:   # loop will not end - run through infinite keep on execution because condition will not become false here
    if num != 3:
        print(num)
    num = num - 1

print("****************************")
# to skip current iteration and proceed to next iteration
# to break while loop at some point - break
number = 10
while number > 1:
    if number == 9:
        number = number - 1 # if we not add this line here still number=9 it will go for infinite loop only 10 will print
        continue
    if number == 3:
        break
    print(number)
    number = number - 1
