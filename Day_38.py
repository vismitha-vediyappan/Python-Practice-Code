#Advance Exception Handling
#5.division using else
try :
    a = int(input("enter 1st no:"))
    b= int(input("enter 2nd no:"))
    c = a / b
except ZeroDivisionError:
    print("division by zero")
else:
    print(c)
    print("division completed sucessfully")

#6.file operation using finally
try:
    file = open("sample.txt","r")
    content = file.read()
    print(content)
    file.close()
except FileNotFoundError:
    print("file operation fail")
finally:
    print("file operation completed ")

#7.login validation using raise
try:
    name = input("enter username:")
    password = int(input("entre password:"))

    if name != "admin":
        raise ValueError("invalid username")

    if password != 12345:
        raise ValueError("invalid password")

    print("login sucessfully")

except ValueError as e:
    print(e)

#8.age validation using raise
try:
    age = int(input("enter age:"))
    if age < 18:
        raise ValueError("error:age must be 18 or above")
    print(age)

except ValueError as e:
    print(e)

#9.marks validation using raise
try:
    mark = int(input("enter mark:"))

    if mark < 0 or mark > 100 :
        raise ValueError("marks must be between 0 and 100")
    print(mark)

except ValueError as e:
    print(e)

#10.bank withdrawl validation
try:
    balance = 5000
    withdraw = int(input("enter amount:"))

    if balance < withdraw:
        raise ValueError("insufficent balance")

    if withdraw == 0 or withdraw < 0:
        raise ValueError("invalid amount")

    remaining_balance = balance - withdraw
    print("withdraw sucessfully")
    print("balanced_amount:",remaining_balance)

except ValueError as e:
    print(e)

#11.custom exception:invalid age error
class InvalidAgeError(Exception):
   pass

def check_age(age):
    try:
        if age < 18:
            raise InvalidAgeError("age must be 18 or above")
        print(age)
    except InvalidAgeError as e:
        print(e)
age = int(input("enter age:"))
check_age(age)

#12.custom insufficient balance errror
class InSufficientBalanceError(Exception):
   pass
def withdraw(amount):
    try:
        balance = 10000
        if balance < amount:
            raise InSufficientBalanceError("insufficent balance")
        print("withdraw sucessfully")
        remaining_balance = balance - amount
        print(remaining_balance)
    except InSufficientBalanceError as e:
        print(e)

amount=int(input("enter amount:"))
withdraw(amount)

#13.custom exception for negative numbers
class negativienumber(Exception):
    pass
try:
    n = int(input("enter number:"))
    if n < 0 :
        raise ValueError("negative number are not allowed")
    print(n)
except ValueError as e:
        print("negative number error:",e)

#14.combinig all four blocks
try:
    a = int(input("enter 1st no:"))
    b = int(input("enter 2nd no:"))
    c= a / b
    print("result:",c)

except ZeroDivisionError:
    print("cannot divide by zero")

else:
    print("division sucessful")

finally:
    print("program execution completed")