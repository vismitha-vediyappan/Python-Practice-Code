#Expection Handling
#1.Division calculator
try:
    a = int(input("enter first no:"))
    b = int(input("enter second no:"))
    c = a / b
    print(c)
except ZeroDivisionError :
    print("cannot divide by zero")

#2.invalid input
try:
    a = int (input("enter a number:"))
    print(a)
except ValueError:
    print("please enter a valid integer")

#3.list index error
try:
    a = [10,20,30]
    print(a[4])
except IndexError:
    print("index is out of range")

#4.multiple exception
try:
    a = int(input("enter 1st no:"))
    b = int(input("enter 2nd no:"))
    c = a / b
    print(c)
except ZeroDivisionError:
    print("cannot divide by zero")
except ValueError:
    print("invalid input")