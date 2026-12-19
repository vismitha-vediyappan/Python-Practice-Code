#Encapsulation
#24.Bankaccount
class bank_account:
    def __init__(self,balance):
        self.__balance = balance


    def balance(self):
            print("balance:",self.__balance)

    def deposit(self,deposit_amount):
        self.__balance += deposit_amount
        print("deposit:",self.__balance)

    def withdraw(self, withdraw_amount):
        self.__balance -= withdraw_amount
        print("withdraw:", self.__balance)

    def total(self):
        print("total:",self.__balance)

check = bank_account(1000)
check.balance()
check.deposit(500)
check.withdraw(200)
check.total()

#25.student(getter and setter)
class student:
    def s_name(self,name):
        self.__name = name

    @property
    def name (self):
        return self.__name

    @name.setter
    def name(self,u_name):
        self.__name = u_name

student1 = student()
student1.s_name("vismitha")
print("student name :",student1.name)
student1.name = "taekook"
print("update name:",student1.name)

#26.vehicle - abstract class
from abc import ABC,abstractmethod

class vehicle(ABC) :
    @abstractmethod
    def car_start(self):
        pass

class car(vehicle):
    def car_start(self):
        print("car starts with a key ")

car1 = car()
car1.car_start()

